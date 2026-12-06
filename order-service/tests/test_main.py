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
    assert response.json["service"] == "order-service"


def test_get_orders(client):
    response = client.get("/orders")

    assert response.status_code == 200
    assert len(response.json) == 2


def test_get_order_by_id(client):
    response = client.get("/orders/1")

    assert response.status_code == 200
    assert response.json["id"] == 1
    assert response.json["product"] == "Laptop Dell"


def test_order_not_found(client):
    response = client.get("/orders/999")

    assert response.status_code == 404
    assert response.json["error"] == "Order not found"