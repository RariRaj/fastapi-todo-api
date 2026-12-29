# To-Do List API

A modular REST API for managing daily tasks, built using
FastAPI, SQLAlchemy, Pydantic and SQLite.

This project demonstrates backend development fundamentals,
database integration, dependency injection, CRUD operations,
pagination and automated API testing.

## Features

- Create, retrieve, update and delete tasks
- SQLite database integration
- Pydantic request and response validation
- Partial updates using PATCH
- Pagination
- HTTP error handling
- Modular service and router architecture
- Automatic Swagger API documentation
- Isolated automated API tests

## Technology Stack

- Python
- FastAPI
- Uvicorn
- SQLAlchemy
- SQLite
- Pydantic
- Pytest
- HTTPX

## Application Architecture

Client
  -> FastAPI Router
  -> Service Layer
  -> SQLAlchemy ORM
  -> SQLite Database

## Project Structure

```text
todo_api/
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── routers/
│   │   └── tasks.py
│   └── services/
│       └── task_service.py
├── tests/
│   ├── conftest.py
│   └── test_tasks.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/RariRaj/fastapi-todo-api.git
cd fastapi-todo-api
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run the Application

```bash
python -m uvicorn app.main:app --reload
```

Application:

http://127.0.0.1:8000

Swagger Documentation:

http://127.0.0.1:8000/docs

ReDoc Documentation:

http://127.0.0.1:8000/redoc

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Home endpoint |
| GET | /health | Health check |
| POST | /tasks | Create a task |
| GET | /tasks | Retrieve tasks |
| GET | /tasks/{task_id} | Retrieve a task |
| PATCH | /tasks/{task_id} | Partially update a task |
| DELETE | /tasks/{task_id} | Delete a task |

## Example Request

POST /tasks

```json
{
    "title": "Learn FastAPI",
    "description": "Complete the To-Do List API",
    "completed": false
}
```

## Pagination

Retrieve tasks using skip and limit parameters:

```http
GET /tasks?skip=0&limit=10
```

## Automated Testing

Run the test suite:

```bash
python -m pytest -v
```

The test suite covers:

- Task creation
- Task retrieval
- Partial updates
- Task deletion
- Pagination
- Validation errors
- Resource-not-found errors

Tests use isolated temporary SQLite databases.


## Technical Concepts and Learning Outcomes

For a detailed overview of the technical concepts
practiced and implemented during this project,
refer to [Learning Notes](LEARNING_NOTES.md).


## Limitations

This is an educational backend project.

The API does not currently implement authentication,
user-specific task ownership or rate limiting.

SQLite requires persistent storage when deployed to a
cloud hosting environment.

## Future Improvements

- JWT authentication
- User-specific task management
- PostgreSQL integration
- Alembic database migrations
- Docker containerization
- CI/CD with GitHub Actions

## Author

Rari Raj