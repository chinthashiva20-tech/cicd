from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_add_numbers():
    response = client.get("/add", params={"a": 2, "b": 3})
    assert response.status_code == 200
    assert response.json() == {"result": 5}


def test_add_numbers_negative():
    response = client.get("/add", params={"a": -1, "b": 1})
    assert response.status_code == 200
    assert response.json() == {"result": 0}
