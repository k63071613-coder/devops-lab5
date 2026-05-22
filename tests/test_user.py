from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_get_existed_user():
    response = client.get("/users/1")
    assert response.status_code == 200
    assert response.json()["id"] == 1
    assert response.json()["name"] == "Ivan"


def test_get_not_existed_user():
    response = client.get("/users/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"


def test_get_users():
    response = client.get("/users/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) >= 2


def test_create_user():
    new_user = {
        "id": 3,
        "name": "Petr",
        "email": "petr@example.com"
    }

    response = client.post("/users/", json=new_user)
    assert response.status_code == 200
    assert response.json()["id"] == 3
    assert response.json()["name"] == "Petr"


def test_create_invalid_user():
    response = client.post("/users/", json={"id": 4})
    assert response.status_code == 400
    assert response.json()["detail"] == "Invalid user data"


def test_delete_user():
    new_user = {
        "id": 10,
        "name": "Delete Me",
        "email": "delete@example.com"
    }

    client.post("/users/", json=new_user)

    response = client.delete("/users/10")
    assert response.status_code == 200
    assert response.json()["id"] == 10

    response_after_delete = client.get("/users/10")
    assert response_after_delete.status_code == 404
