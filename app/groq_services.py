import os
import json
from groq import Groq
from pydantic import BaseModel
from dotenv import load_dotenv
from typing import List, Union

load_dotenv()

class AnalysisResult(BaseModel):
    score: Union[str, int, float] 
    summary: str
    missing_skills: Union[str, List[str]]
    improvement_suggestions: Union[str, List[str]]

class GroqService:
    def __init__(self):
        self.client = Groq(api_key=os.getenv('GROQ_API_KEY'))

    def analyze_resume(self, resume_text, job_description):
        # We put the Scoring Rubric in the System Message
        rubric = """
        SCORING RULES:
        - 90-100: Perfect Match (All skills + required years of experience).
        - 75-89: Strong Match (All core skills, missing minor 'nice-to-haves').
        - 50-74: Moderate Match (Right background, lacks specific tech stack).
        - 0-49: Weak Match (Missing core technical requirements).
        
        IMPORTANT: Return the score as a WHOLE NUMBER between 0 and 100.
        If the match is 0.8, you MUST return 80. Never return decimals.
        """

        completion = self.client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "system", 
                    "content": (
                        f"You are a recruitment expert. {rubric} "
                        "You MUST return a JSON object. Do not include any text other than JSON. "
                        "Keys: 'score', 'summary', 'missing_skills', 'improvement_suggestions'."
                    )
                },
                {
                    "role": "user", 
                    "content": f"Resume: {resume_text}\nJob Description: {job_description}"
                }
            ],
            response_format={"type": "json_object"}
        )
        
        raw_content = completion.choices[0].message.content
        print(f"DEBUG GROQ RESPONSE: {raw_content}")
        
        content = json.loads(raw_content)
        return AnalysisResult(**content)

groq_service = GroqService()