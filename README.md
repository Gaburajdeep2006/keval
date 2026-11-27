# Student Information System

A simple Flask web application that collects student details and displays them after submission.

## Run locally

1. Install Python.
2. Open a terminal in this project folder.
3. Create and activate a virtual environment (optional but recommended):
   - Windows: `py -m venv venv` then `venv\\Scripts\\activate`
4. Install packages: `pip install -r requirements.txt`
5. Start: `python app.py`
6. Open http://127.0.0.1:5000 in your browser.

## Deploy on Render

1. Push this project to a GitHub repository.
2. In Render, choose **New + → Web Service** and connect the repository.
3. Build command: `pip install -r requirements.txt`
4. Start command: `gunicorn app:app`
5. Click **Deploy Web Service**.

This starter app displays submitted information for that request only; it does not save records to a database.
