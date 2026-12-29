# Learning Notes – To-Do List REST API

## 1. Project overview

I practiced FastAPI fundamentals and applied them by building a modular To-Do List API using Python, FastAPI, Pydantic, SQLAlchemy and SQLite. The project supports persistent CRUD operations, partial updates, request validation, pagination, error handling and automated API testing.

**Project objective:** Understand how a backend application receives HTTP requests, validates input, performs business logic and database operations, and returns structured responses.

**Deployment status:** Local development; cloud deployment is planned for later.

## 2. Technologies and tools practiced

| Technology | What I practiced |
| --- | --- |
| Python 3 | Functions, classes, type hints, decorators, generators and exception handling |
| FastAPI | REST endpoints, routers, dependency injection and application lifecycle |
| Uvicorn | Running an ASGI application and development reload |
| Pydantic v2 | Request validation, response schemas and serialization |
| SQLAlchemy ORM | Database models, engines, sessions, queries and transactions |
| SQLite | File-based relational database and persistent task storage |
| Pytest | Automated tests, fixtures, assertions and parameterization |
| TestClient / HTTPX | Programmatic API requests and response verification |
| Swagger UI / ReDoc / OpenAPI | Interactive API testing and API documentation |
| Git / GitHub | Version control, commits, repository organization and documentation |
| VS Code / PowerShell | Development, virtual environments and terminal commands |

## 3. Python programming concepts

- **Functions and type hints:** Defined typed endpoint and service functions, including return annotations such as `Task | None` and `list[Task]`.
- **Classes and inheritance:** Created Pydantic models using `BaseModel` and ORM models using SQLAlchemy's declarative base.
- **Decorators:** Used route decorators, `@field_validator`, `@classmethod`, `@asynccontextmanager`, `@pytest.fixture` and `@pytest.mark.parametrize`.
- **Optional and union types:** Used `str | None` for nullable descriptions and omitted update fields.
- **Generic types and annotations:** Used `Annotated`, `Mapped[int]`, `Mapped[str]` and typed lists.
- **Dictionaries and keyword unpacking:** Converted validated input using `model_dump()` and created ORM objects using `Task(**payload.model_dump())`.
- **Loops and dynamic attribute assignment:** Applied partial updates with `for key, value in update_data.items()` and `setattr(task, key, value)`.
- **Generators and `yield`:** Supplied a resource, suspended execution and performed cleanup afterward.
- **Exception handling:** Used `try`, `except`, `finally`, `raise HTTPException(...)` and bare `raise` after database rollback.
- **Context managers:** Used `with TestClient(app)` and `@asynccontextmanager` for resource lifecycle management.
- **Date and time handling:** Generated UTC creation timestamps using `datetime` and `timezone`.
- **Path management:** Used `pathlib.Path` to resolve the SQLite database path relative to the project.
- **Modules and packages:** Organized Python files into packages using `__init__.py` and absolute imports.

## 4. HTTP, REST API and CRUD fundamentals

- Understood the client–server request/response model.
- Designed resource-oriented URLs around the noun `tasks`.
- Implemented HTTP methods: GET, POST, PATCH and DELETE.
- Practiced CRUD: Create, Read, Update and Delete.
- Distinguished full replacement using PUT from partial updates using PATCH.
- Used JSON request bodies and JSON responses.
- Used path parameters for individual task IDs and query parameters for pagination.
- Understood HTTP headers, status codes and the meaning of successful versus unsuccessful requests.
- Practiced API requests through Swagger UI and Python test clients.

### API endpoints implemented

| Method | Endpoint | Purpose | Success status |
| --- | --- | --- | --- |
| GET | `/` | Welcome endpoint | 200 |
| GET | `/health` | Application responsiveness check | 200 |
| POST | `/tasks` | Create a task | 201 |
| GET | `/tasks` | Retrieve a paginated task list | 200 |
| GET | `/tasks/{task_id}` | Retrieve one task | 200 |
| PATCH | `/tasks/{task_id}` | Partially update a task | 200 |
| DELETE | `/tasks/{task_id}` | Delete a task | 204 |

### HTTP status codes practiced

- `200 OK`: Successful retrieval or update.
- `201 Created`: Successful task creation.
- `204 No Content`: Successful deletion with an empty response body.
- `404 Not Found`: Requested task does not exist.
- `422 Unprocessable Content`: Request data fails validation.
- `500 Internal Server Error`: Unexpected application or database failure; understood the distinction from deliberate client-facing errors.

## 5. FastAPI concepts

- Created a FastAPI application using `FastAPI()`.
- Declared endpoints using route decorators.
- Organized related endpoints using `APIRouter(prefix="/tasks", tags=["Tasks"])`.
- Registered the router using `app.include_router()`.
- Used typed path parameters, query parameters and Pydantic request bodies.
- Used `Query()` with inclusive range constraints.
- Configured response models and explicit HTTP status codes.
- Used `HTTPException` to return meaningful 404 errors.
- Used `Response(status_code=204)` for an empty DELETE response.
- Explored automatically generated API documentation at `/docs`, `/redoc` and `/openapi.json`.
- Understood the roles of FastAPI, ASGI and Uvicorn.
- Practiced starting the application with:

```powershell
python -m uvicorn app.main:app --reload
```

### Dependency injection and resource management

Implemented request-scoped database sessions using `Depends(get_db)`:

```python
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

Concepts practiced:

- Dependency injection through `Depends()`.
- Creating and supplying a database session per request that needs it.
- Difference between `return` and `yield`.
- Cleanup using `try/finally`.
- Replacing dependencies during tests.

### Application lifespan and asynchronous concepts

Implemented startup and shutdown management:

```python
@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    try:
        yield
    finally:
        engine.dispose()
```

- Created missing tables during startup.
- Released idle database pool resources during shutdown.
- Understood the difference between application-level and request-level resource lifecycles.
- Understood synchronous functions, coroutines, asynchronous generators, `async def` and `await`.
- Used regular `def` CRUD endpoints because the project uses synchronous SQLAlchemy.
- Learned that declaring an asynchronous function does not automatically make synchronous database operations non-blocking.

## 6. Pydantic validation and schemas

Created three independent API schemas:

| Schema | Purpose |
| --- | --- |
| `TaskCreate` | Validate data for creation |
| `TaskUpdate` | Validate partial changes |
| `TaskResponse` | Define the public response representation |

Practiced:

- Required fields and optional fields with default values.
- Reusable title constraint through `Annotated` and `StringConstraints`.
- Whitespace trimming and title length validation (1–100 characters).
- Boolean validation for task completion.
- Rejecting unexpected input fields using `ConfigDict(extra="forbid")`.
- Custom field validation with `@field_validator`.
- Rejecting explicit null for non-nullable update fields while allowing omission.
- Distinguishing an omitted description from an explicit JSON null.
- Converting models to dictionaries using `model_dump()`.
- Implementing partial updates using `model_dump(exclude_unset=True)`.
- Reading ORM object attributes through `ConfigDict(from_attributes=True)`.
- Normalizing response dates to UTC.
- Returning only the declared public fields through `response_model`.
- Separating client-provided data from server-generated ID and creation timestamp.

## 7. SQLAlchemy ORM and SQLite

### Database configuration

- Created a persistent local SQLite database (`todo.db`).
- Built a database URL using an absolute file path.
- Configured the SQLAlchemy engine with `create_engine()`.
- Used `connect_args={"check_same_thread": False}` for SQLite connections.
- Created a session factory using `sessionmaker()`.
- Configured `autoflush=False` and `autocommit=False`.
- Understood the difference between an engine, connection pool, session factory and individual session.
- Avoided sharing a single mutable session across requests.

### Database model

Created the `Task` ORM model using SQLAlchemy's typed declarative mapping.

| Field | Type | Purpose |
| --- | --- | --- |
| `id` | Integer, primary key | Unique task identifier |
| `title` | String, non-null | Task title |
| `description` | Text, nullable | Optional task description |
| `completed` | Boolean, non-null | Completion flag, defaults to false |
| `created_at` | DateTime, non-null | UTC creation timestamp |

Practiced:

- `DeclarativeBase`, `Mapped` and `mapped_column`.
- Table names, primary keys, column types, defaults and nullability.
- ORM metadata registration and `Base.metadata.create_all()`.
- Persistent file-based storage rather than a temporary Python dictionary.
- Difference between API validation and database constraints.
- Understood the limitation of `String(100)` in SQLite: enforce the title length at the API and consider a CHECK constraint for arbitrary database writes.

### ORM operations and transactions

| Operation | SQLAlchemy method or construct |
| --- | --- |
| Insert | `db.add(task)` |
| Retrieve by primary key | `db.get(Task, task_id)` |
| List records | `select(Task)`, `db.scalars(statement).all()` |
| Update | Modify ORM attributes using `setattr()` |
| Delete | `db.delete(task)` |
| Persist changes | `db.commit()` |
| Reload stored values | `db.refresh(task)` |
| Handle failed transactions | `db.rollback()` |
| Release session resources | `db.close()` |

Learned the transaction concepts behind flush, commit, rollback and refresh. Used `SQLAlchemyError` handling to roll back failed writes and re-raise the original exception.

## 8. Service layer and modular architecture

Implemented separate CRUD service functions:

- `create_task()`
- `get_tasks()`
- `get_task()`
- `update_task()`
- `delete_task()`

The service layer performs ORM operations, while the router handles HTTP-specific behavior. A missing task is represented by `None` or `False` in the service and translated into HTTP 404 by the router.

Architecture:

```text
Client / Swagger UI
        |
        v
FastAPI router + Pydantic validation + database dependency
        |
        v
Task service
        |
        v
SQLAlchemy ORM and Session
        |
        v
SQLite database
        |
        v
Public response schema -> HTTP response
```

Practiced separation of concerns, reusable functions, modular design and maintainability.

## 9. Pagination

Implemented offset-based database pagination:

```python
statement = (
    select(Task)
    .order_by(Task.id)
    .offset(skip)
    .limit(limit)
)
```

- `skip`: Number of records to skip; default 0 and minimum 0.
- `limit`: Maximum number of records returned; default 10 and permitted range 1–100.
- Used deterministic ordering by primary key.
- Applied pagination at the database level, rather than retrieving all records and slicing them in Python.

Example:

```http
GET /tasks?skip=2&limit=2
```

Understood why pagination improves handling of large collections, and why high offsets may be inefficient at scale.

## 10. Error handling and debugging

- Returned 404 when an individual task was not found.
- Returned an empty list with 200 for an empty task collection.
- Relied on FastAPI/Pydantic for 422 validation errors.
- Used rollback after failed database writes.
- Re-raised unexpected exceptions instead of returning misleading success responses.
- Practiced reading terminal tracebacks and identifying the failing file and line.
- Understood how to distinguish missing packages, invalid request bodies, missing records and server-side errors.
- Used `python -m pip` and `python -m uvicorn` to avoid confusion between global Python packages and a virtual environment.

## 11. Automated testing

Prepared automated API integration tests using Pytest and TestClient.

### Concepts practiced

- Test discovery through `test_*.py` files and `test_*` functions.
- Assertions for HTTP status codes and response content.
- Reusable fixtures with `@pytest.fixture`.
- Shared fixture configuration in `tests/conftest.py`.
- Temporary test database paths using `tmp_path`.
- Dependency replacement through `app.dependency_overrides`.
- Temporary engine and dependency changes using `monkeypatch`.
- Application startup and shutdown using the TestClient context manager.
- Test isolation: independent database per test case, without modifying the local application database.
- Positive tests, negative tests and regression testing.
- Parameterized tests with `@pytest.mark.parametrize`.

### Test scenarios

| Category | Scenarios |
| --- | --- |
| Health | Health endpoint responds successfully |
| Create | Valid task created with expected default fields |
| Read | Empty collection and retrieval by task ID |
| Update | Partial update preserves unchanged fields; nullable description can be cleared |
| Delete | Empty 204 response and subsequent 404 |
| Pagination | Correct subset, order and invalid limits |
| Missing resources | GET, PATCH and DELETE return 404 |
| Validation | Empty, whitespace-only and overlength titles; explicit null title update |

The planned suite contains 12 test functions producing 18 test cases through parameterization. Confirm the actual passing count by running the local test suite.

```powershell
python -m pytest -v
```

## 12. Environment management and Git/GitHub

- Created an isolated Python virtual environment (`.venv`) for this project.
- Practiced environment activation, installing dependencies and checking the active interpreter.
- Recorded installed dependencies in `requirements.txt`.
- Used a modular directory structure.
- Used `.gitignore` to exclude virtual environments, cache files, local databases and secrets.
- Practiced `git status`, `git add`, `git commit` and `git push`.
- Prepared repository documentation using Markdown and a project README.

### Project structure

```text
todo_api/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── routers/
│   │   ├── __init__.py
│   │   └── tasks.py
│   └── services/
│       ├── __init__.py
│       └── task_service.py
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   └── test_tasks.py
├── .gitignore
├── requirements.txt
├── README.md
└── LEARNING_NOTES.md
```

## 13. Practical learning outcomes

Through this project, I learned how to:

1. Design and implement a complete REST CRUD API.
2. Validate client data and define a stable API response contract.
3. Integrate FastAPI with a relational database using an ORM.
4. Manage database sessions and application resources safely.
5. Implement database transactions and meaningful error handling.
6. Structure backend code into independent modules and services.
7. Implement database-level pagination.
8. Prepare automated tests using isolated databases and dependency overrides.
9. Document and maintain a backend project using Git and GitHub.

## 14. Studied or planned for future implementation

These concepts are related to the project but are not implemented as features of this To-Do List API:

- JWT authentication, authorization and user-specific task ownership.
- PostgreSQL integration and Alembic database migrations.
- Async SQLAlchemy and asynchronous database drivers.
- Rate limiting, structured logging and production monitoring.
- Docker containerization and GitHub Actions CI/CD.
- Cursor-based pagination, filtering and sorting.
- Render cloud deployment and durable cloud database storage.

**Note:** The current `/health` endpoint checks application responsiveness, not database readiness. Cloud deployment has been postponed. The API is a learning project and does not yet provide authenticated multi-user task management.
