# TaskFlow — Full-Stack Django Task Manager

A beautiful, production-ready task management web app built with Django.

## Features
- 🔐 User registration & login with secure password hashing
- ✅ Create, edit, delete tasks
- 🎨 Set priority (High / Medium / Low) and status (To Do / In Progress / Done)
- 📅 Due dates with overdue highlighting
- 📊 Live dashboard stats
- 🔍 Filter tasks by status and priority
- ⚡ Instant status updates via AJAX
- 📱 Responsive design

## Tech Stack
- **Backend**: Django 5.x · SQLite
- **Frontend**: Vanilla HTML/CSS/JS with Inter font + Font Awesome
- **Hosting**: Railway (free tier)
- **Static files**: WhiteNoise
- **WSGI**: Gunicorn

## Local Setup
```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser   # optional
python manage.py runserver
```

## Deployment (Railway)
This project is pre-configured for Railway:
- `Procfile` → gunicorn command
- `runtime.txt` → Python 3.11
- `WhiteNoise` → static file serving
- `SECRET_KEY` set via Railway environment variable
