# To-Do List API

A RESTful task management API built using FastAPI, SQLAlchemy, Pydantic and SQLite.

## Project Objective

Build a backend application that allows users to create, retrieve, update and delete tasks using REST API endpoints.

## Planned Features

- Task CRUD operations
- SQLite database integration
- Pydantic request and response validation
- Pagination
- Layered application architecture
- Automated testing with Pytest
- Swagger UI documentation

## Technology Stack

- Python 3.11
- FastAPI
- Uvicorn
- SQLAlchemy
- SQLite
- Pydantic
- Pytest
- HTTPX

## Run Locally

1. Create and activate a Python virtual environment.
2. Install the dependencies using `python -m pip install -r requirements.txt`.
3. Start the application using `python -m uvicorn app.main:app --reload`.
4. Open `http://127.0.0.1:8000/docs` to access the API documentation.

## Project Status

In development — initial project structure and basic health endpoint implemented.