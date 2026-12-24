from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["service"] == "Sentinel API"


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_create_task():
    response = client.post("/tasks", json={"title": "Verify Trivy scan"})
    assert response.status_code == 201
    assert response.json()["title"] == "Verify Trivy scan"