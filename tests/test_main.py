"""Automated tests for the demonstration API."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root_returns_api_information() -> None:
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {
        "message": "CI Demonstration API",
        "status": "running",
    }


def test_health_check_returns_healthy() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_greet_returns_personalized_message() -> None:
    response = client.post("/greet", json={"name": "Ahsan"})
    assert response.status_code == 200
    assert response.json() == {"message": "Hello, Ahsan!"}


def test_greet_rejects_empty_name() -> None:
    response = client.post("/greet", json={"name": ""})
    assert response.status_code == 422
