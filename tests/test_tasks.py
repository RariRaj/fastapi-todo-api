
import pytest
#Test 1: Health endpoint
def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy"
    }
#Test 2: Create a task
def test_create_task(client):

    payload = {
        "title": "Learn FastAPI",
        "description": "Practice automated testing"
    }

    response = client.post(
        "/tasks",
        json=payload
    )

    assert response.status_code == 201

    data = response.json()

    assert data["id"] > 0
    assert data["title"] == "Learn FastAPI"
    assert data["description"] == "Practice automated testing"
    assert data["completed"] is False
    assert "created_at" in data
#Test 3: Retrieve an empty list
def test_empty_tasks(client):

    response = client.get("/tasks")

    assert response.status_code == 200
    assert response.json() == []
#Test 4: Retrieve a specific task
def test_get_task(client):

    create_response = client.post(
        "/tasks",
        json={"title": "Learn SQLAlchemy"}
    )

    assert create_response.status_code == 201

    task_id = create_response.json()["id"]

    response = client.get(f"/tasks/{task_id}")

    assert response.status_code == 200
    assert response.json()["id"] == task_id
    assert response.json()["title"] == "Learn SQLAlchemy"
#Test 5: Update a task
def test_update_task(client):

    create_response = client.post(
        "/tasks",
        json={
            "title": "Learn Pydantic",
            "description": "Study schemas"
        }
    )

    assert create_response.status_code == 201

    task_id = create_response.json()["id"]

    response = client.patch(
        f"/tasks/{task_id}",
        json={"completed": True}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["completed"] is True
    assert data["title"] == "Learn Pydantic"
    assert data["description"] == "Study schemas"
#Test 6: Clear an optional description
def test_clear_description(client):

    created = client.post(
        "/tasks",
        json={
            "title": "Practice PATCH",
            "description": "Temporary description"
        }
    )

    assert created.status_code == 201

    task_id = created.json()["id"]

    response = client.patch(
        f"/tasks/{task_id}",
        json={"description": None}
    )

    assert response.status_code == 200
    assert response.json()["description"] is None
#Test 7: Delete a task
def test_delete_task(client):

    create_response = client.post(
        "/tasks",
        json={"title": "Temporary task"}
    )

    assert create_response.status_code == 201

    task_id = create_response.json()["id"]

    response = client.delete(f"/tasks/{task_id}")

    assert response.status_code == 204
    assert response.content == b""

    get_response = client.get(f"/tasks/{task_id}")

    assert get_response.status_code == 404
#Test 8: Pagination
def test_pagination(client):

    for i in range(5):

        response = client.post(
            "/tasks",
            json={"title": f"Task {i + 1}"}
        )

        assert response.status_code == 201

    response = client.get(
        "/tasks",
        params={"skip": 2, "limit": 2}
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) == 2
    assert data[0]["title"] == "Task 3"
    assert data[1]["title"] == "Task 4"
#Test 9: Nonexistent task operations
@pytest.mark.parametrize(
    "method",
    ["GET", "PATCH", "DELETE"]
)
def test_task_not_found(client, method):

    kwargs = {}

    if method == "PATCH":
        kwargs["json"] = {"completed": True}

    response = client.request(
        method,
        "/tasks/99999",
        **kwargs
    )

    assert response.status_code == 404
    assert response.json() == {
        "detail": "Task not found"
    }
#Test 10: Invalid title validation
@pytest.mark.parametrize(
    "title",
    ["", "   ", "a" * 101]
)
def test_invalid_title(client, title):

    response = client.post(
        "/tasks",
        json={"title": title}
    )

    assert response.status_code == 422
#Test 11: Invalid pagination
@pytest.mark.parametrize(
    "params",
    [
        {"skip": -1},
        {"limit": 0},
        {"limit": 101}
    ]
)
def test_invalid_pagination(client, params):

    response = client.get(
        "/tasks",
        params=params
    )

    assert response.status_code == 422
#Test 12: Invalid PATCH request
def test_invalid_update(client):

    created = client.post(
        "/tasks",
        json={"title": "Learn testing"}
    )

    assert created.status_code == 201

    task_id = created.json()["id"]

    response = client.patch(
        f"/tasks/{task_id}",
        json={"title": None}
    )

    assert response.status_code == 422
