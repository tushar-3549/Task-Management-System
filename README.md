# Task Management System

## Backend
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py migrate tasks --database=tasks_db
python manage.py runserver

## Frontend
cd frontend
npm install
npm start
