# Architect Portfolio (Django + SQLite)

Professional, responsive portfolio website for an architect with 20 years of experience.
Website text, profile details, services, projects, and contact details can be edited in Django Admin.

## Requirements
- Python 3.10+
- Django 4.2+ (or compatible newer release)

## Setup
```bash
cd architect_portfolio
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open:
- Website: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/

After signing in to Admin, edit the single **Portfolio Content** record. Add, edit, or remove **Projects** and **Services** as needed.

SQLite is configured by default. This is a starter project; configure production hosting, secure secret settings, HTTPS, and backups before deployment.
