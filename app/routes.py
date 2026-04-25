from flask import Blueprint, request, jsonify
from .models import db, User, Analysis
from .gemini_services import gemini_service
from .groq_services import groq_service 

main = Blueprint('main', __name__)

@main.route('/api/analyze', methods=['POST'])
def analyze():
    data = request.get_json()
    
    # 1. Extract choice and ALL other fields
    choice = data.get('choice', 1)
    user_id = data.get('user_id')
    job_title = data.get('job_title')
    company_name = data.get('company_name')
    resume_text = data.get('resume_text')
    job_description = data.get('job_description')

    # 2. Validation
    if not all([resume_text, job_description, user_id, job_title, company_name]):
        return jsonify({"error": "Missing required fields"}), 400

    # --- Helper Functions ---
    def stringify(value):
        if isinstance(value, list):
            return ", ".join(value)
        return str(value)

    def clean_score(raw_value):
        """Converts any AI output into a universal 0-100 integer."""
        try:
            clean_val = str(raw_value).replace('%', '').split('/')[0].strip()
            score_float = float(clean_val)
            
            if 0 < score_float <= 1.0:
                return int(score_float * 100)
            
            return int(min(max(score_float, 0), 100))
        except (ValueError, TypeError):
            mapping = {"good": 80, "moderate": 50, "bad": 20, "high": 90, "low": 30}
            return mapping.get(str(raw_value).lower(), 50)

    try:
        # 3. Call the selected AI Service and set the model label
        if choice == 2:
            result = groq_service.analyze_resume(resume_text, job_description)
            model_label = "Groq (Llama 3)"
        else:
            result = gemini_service.analyze_resume(resume_text, job_description)
            model_label = "Gemini 2.0"

        # 4. Universal Scoring Logic
        final_score = clean_score(result.score)

        # 5. Map to Database Model (including the new ai_model field)
        new_analysis = Analysis( 
            user_id=user_id,
            job_title=job_title,
            company_name=company_name,
            ai_model=model_label,  # <--- This saves the AI used to the DB
            job_description=job_description,
            score=str(final_score),
            summary=result.summary,
            missing_skills=stringify(result.missing_skills),
            improvement_suggestions=stringify(result.improvement_suggestions)
        )
        
        db.session.add(new_analysis)
        db.session.commit()
        
        # 6. Prepare JSON-friendly result
        response_data = result.dict()
        response_data['score'] = final_score

        return jsonify({
            "message": f"Analysis completed successfully using {model_label}",
            "data": response_data
        }), 200
        
    except Exception as e:
        db.session.rollback()
        print(f"Error during analysis: {e}") 
        return jsonify({"error": str(e)}), 500