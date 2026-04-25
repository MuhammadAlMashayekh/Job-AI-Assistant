import os
from flask import Flask, app
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv
from .models import db
from flask_cors import CORS
from .routes import main

load_dotenv()

def create_app():
    load_dotenv()
    app = Flask(__name__)
    CORS(app, resources={r"/api/*": {"origins": "*"}})    
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///job_ai_assistant.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)

    with app.app_context():
        db.create_all()
        print("Database and tables created!")
    
    from .routes import main
    app.register_blueprint(main)

    return app