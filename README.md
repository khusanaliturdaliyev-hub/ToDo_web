# Todo App

A simple and clean task management application built with Django.

## Features
- User registration & login
- Create, update, and delete tasks
- Tag tasks for better organization
- Profile dashboard with task statistics

## Local Setup

```bash
# 1. Clone the repo
git clone https://github.com/khusanaliturdaliyev-hub/ToDo_web.git
cd ToDo_web

# 2. Create virtual environment
python -m venv .venv
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Mac/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set up environment variables
cp .env.example .env
# Edit .env with your values

# 5. Apply migrations
python manage.py migrate

# 6. Collect static files
python manage.py collectstatic

# 7. Run the server
python manage.py runserver
```

## Deployment (PythonAnywhere)

1. Upload project files
2. Create a virtual environment and install `requirements.txt`
3. Set environment variables in `.env`
4. Run `python manage.py migrate` and `python manage.py collectstatic`
5. Configure WSGI to point to `core.wsgi`

## Tech Stack
- **Backend:** Django 6.0
- **Frontend:** Vanilla CSS (custom design system)
- **Database:** SQLite (development) / PostgreSQL (production)
- **Static files:** WhiteNoise
