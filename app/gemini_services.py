import os
from google import genai
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()

class AnalysisResult(BaseModel):
    score: str
    summary: str
    missing_skills: str
    improvement_suggestions: str

class GeminiService:
    def __init__(self):
        self.client = genai.Client(api_key=os.getenv('GEMINI_API_KEY'))

    def analyze_resume(self, resume_text, job_description):
        # The Rubric ensures the AI uses a 0-100 scale consistently
        rubric = """
        SCORING RULES:
        - 90-100: Perfect Match (All skills + required years of experience).
        - 70-89: Strong Match (All core skills, missing minor 'nice-to-haves').
        - 50-69: Moderate Match (Right background, lacks specific tech stack).
        - 0-49: Weak Match (Missing core technical requirements).
        
        IMPORTANT: Return the score as a WHOLE NUMBER (e.g., "85"). 
        Never use decimals (0.8) or fractions (8/10).
        """

        prompt = f"""
        {rubric}
        
        TASK: Analyze how well this resume matches the job description.
        RESUME: {resume_text}
        JOB DESCRIPTION: {job_description}
        """

        response = self.client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt,
            config={
                'response_mime_type': 'application/json',
                'response_schema': AnalysisResult,
            }
        )
        return response.parsed

gemini_service = GeminiService()