
import pytest

from app.main import app


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"
    assert response.json["service"] == "user-service"


def test_get_users(client):
    response = client.get("/users")

    assert response.status_code == 200
    assert len(response.json) == 2


def test_get_user_by_id(client):
    response = client.get("/users/1")

    assert response.status_code == 200
    assert response.json["id"] == 1
    assert response.json["name"] == "Nguyen Van A"


def test_user_not_found(client):
    response = client.get("/users/999")

    assert response.status_code == 404
    assert response.json["error"] == "User not found"
