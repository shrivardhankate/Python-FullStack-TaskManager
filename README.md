# Task Manager — Python Full Stack Web Application

A full stack task management application built using Python, Django and Django REST Framework.

## Features

- User registration, login and logout
- Task creation, editing, completion and deletion
- Search and filtering
- Task priorities and deadlines
- User-specific dashboards
- RESTful CRUD APIs
- Authentication and access control
- Automated testing

## Technology Stack

- Frontend: HTML, CSS, JavaScript
- Backend: Python, Django
- Database: SQLite / PostgreSQL
- API: Django REST Framework
- Testing: Django TestCase
- Version Control: Git and GitHub

## Security Features

- CSRF protection
- Password hashing
- User-specific access control
- IDOR protection through ownership checks
- Input validation
- Authenticated REST APIs
- Environment-based secret management

## Installation

1. Clone the repository.
2. Create and activate a Python virtual environment.
3. Install dependencies using `pip install -r requirements.txt`.
4. Copy `.env.example` to `.env` and configure a secret key.
5. Run `python manage.py migrate`.
6. Run `python manage.py runserver`.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /api/tasks/ | List tasks |
| POST | /api/tasks/ | Create task |
| GET | /api/tasks/{id}/ | Retrieve task |
| PATCH | /api/tasks/{id}/ | Update task |
| DELETE | /api/tasks/{id}/ | Delete task |

## Run Tests

`python manage.py test tasks`

## Author

Shrivardhan Kate

Developed as a practical Python Full Stack Development project with a focus on secure web application development.