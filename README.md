# Student Mark Management V1

A simple Django-based student marks management project with additional standalone student management scripts.

## Project Overview

- Django web project located in `student_project/`
- Main app: `students`
- Basic homepage rendered from `students/views.py` and `students/templates/home.html`
- SQLite database used by Django at `student_project/db.sqlite3`
- Additional CLI student management scripts under `student_project/student_management/`

## Features

- Django web server with a home page
- Student data storage using SQLite
- CLI tools for adding, viewing, deleting, updating, and searching students
- AI prediction support in `student_management_v2.py` via `student_management/ai_model.py`

## Setup

1. Install Python 3.11+ if needed.
2. Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

3. Install Django:

```powershell
pip install django
```

4. Run migrations:

```powershell
cd student_project
python manage.py migrate
```

## Run the Django App

From `student_project/`:

```powershell
python manage.py runserver
```

Then open `http://127.0.0.1:8000/` in your browser.

## Run CLI Student Management Scripts

From `student_project/`:

```powershell
python student_management\student_management_v2.py
```

or

```powershell
python student_management\student_management_v1.py
```

## Project Structure

- `student_project/manage.py` — Django management entrypoint
- `student_project/student_ai/` — Django settings, URLs, WSGI/ASGI configuration
- `student_project/students/` — Django app for views and templates
- `student_project/student_management/` — CLI student management scripts
- `student_project/students.json` — data storage for CLI version 2
- `student_project/students.txt` — data storage for CLI version 1 (optional)

## Notes

- `DEBUG` is enabled in Django settings for development.
- The current Django project does not define student models in `students/models.py`.
- The CLI scripts are standalone and store data locally in JSON or text files.
