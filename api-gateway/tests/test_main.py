from app.main import app


def test_health():
    client = app.test_client()

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"
    assert response.json["service"] == "api-gateway"


def test_proxy_users(monkeypatch):
    client = app.test_client()

    class MockResponse:
        content = b'[{"id": 1, "name": "Nguyen Van A"}]'
        status_code = 200
        headers = {"Content-Type": "application/json"}

    def mock_get(url, timeout):
        assert url == "http://localhost:5001/users"
        return MockResponse()

    monkeypatch.setattr("app.main.requests.get", mock_get)

    response = client.get("/api/users")

    assert response.status_code == 200
    assert b"Nguyen Van A" in response.data


def test_proxy_orders(monkeypatch):
    client = app.test_client()

    class MockResponse:
        content = b'[{"id": 1, "product": "Laptop Dell"}]'
        status_code = 200
        headers = {"Content-Type": "application/json"}

    def mock_get(url, timeout):
        assert url == "http://localhost:5002/orders"
        return MockResponse()

    monkeypatch.setattr("app.main.requests.get", mock_get)

    response = client.get("/api/orders")

    assert response.status_code == 200
    assert b"Laptop Dell" in response.data


def test_proxy_user_not_found(monkeypatch):
    client = app.test_client()

    class MockResponse:
        content = b'{"error": "User not found"}'
        status_code = 404
        headers = {"Content-Type": "application/json"}

    def mock_get(url, timeout):
        return MockResponse()

    monkeypatch.setattr("app.main.requests.get", mock_get)

    response = client.get("/api/users/999")

    assert response.status_code == 404
    assert b"User not found" in response.data
def test_user_service_unavailable(monkeypatch):
    import requests

    def mock_get(*args, **kwargs):
        raise requests.exceptions.ConnectionError(
            "Connection refused"
        )

    monkeypatch.setattr(requests, "get", mock_get)

    client = app.test_client()
    response = client.get("/api/users")

    assert response.status_code == 502
    assert response.get_json()["error"] == "Bad Gateway"
    assert response.get_json()["message"] == (
        "Downstream service is unavailable"
    )