from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class User(db.Model):
    test_number = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.now)

    # Relationship to link analyses to a specific user
    analyses = db.relationship('Analysis', backref='user', lazy=True)

    def to_dict(self):
        return {
            "test_number": self.test_number,
            "username": self.username,
            "email": self.email
        }

class Analysis(db.Model):
    test_number = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.test_number'), nullable=False)
    ai_model = db.Column(db.String(50))
    # Job Information
    job_title = db.Column(db.String(200), nullable=False)
    company_name = db.Column(db.String(200), nullable=False)
    job_description = db.Column(db.Text, nullable=False)
    
    # AI Analysis Results (New Columns)
    score = db.Column(db.String(50), nullable=True)
    summary = db.Column(db.Text, nullable=True)
    missing_skills = db.Column(db.Text, nullable=True)
    improvement_suggestions = db.Column(db.Text, nullable=True)
    
    # Original field kept for backward compatibility or raw storage
    analysis_result = db.Column(db.Text, nullable=True)
    
    created_at = db.Column(db.DateTime, default=datetime.now)

    def to_dict(self):
        return {
            "test_number": self.test_number,
            "user_id": self.user_id,
            "ai_model": self.ai_model,
            "job_title": self.job_title,
            "company_name": self.company_name,
            "job_description": self.job_description,
            "score": self.score,
            "summary": self.summary,
            "missing_skills": self.missing_skills,
            "improvement_suggestions": self.improvement_suggestions,
            "analysis_result": self.analysis_result,
            "created_at": self.created_at.isoformat()
        }