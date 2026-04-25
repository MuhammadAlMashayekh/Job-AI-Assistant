# Job-AI-Assistant
# Job AI Assistant 🤖
A Flask-based web application that compares resumes against job descriptions using **Gemini 2.0** and **Llama 3 (Groq)**.

## Features
* **Dual-AI Analysis:** Get feedback from two different LLMs simultaneously.
* **Score Normalization:** Custom logic to standardize AI feedback into a 0-100 score.
* **History Tracking:** All analyses are saved to a SQLite database.

## Tech Stack
* **Backend:** Python, Flask, SQLAlchemy
* **AI:** Google Generative AI, Groq API
* **Database:** SQLite

## How to Run
1. Clone the repo.
2. Install requirements: `pip install -r requirements.txt`.
3. Create your .env file and add your API keys to it.
4. Run `python run.py`.
