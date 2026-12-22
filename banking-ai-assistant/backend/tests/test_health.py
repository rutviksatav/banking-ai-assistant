from fastapi.testclient import TestClient

from backend.app.core.config import settings
from backend.app.main import app

client = TestClient(app)


def test_health_status_code():
    response = client.get("/api/v1/health")

    assert response.status_code == 200


def test_health_response():
    response = client.get("/api/v1/health")

    assert response.json() == {
        "status": "healthy",
        "service": settings.app_name,
        "version": settings.app_version,
        "environment": settings.environment,
    }


def test_invalid_endpoint():
    response = client.get("/api/v1/invalid")

    assert response.status_code == 404


def test_invalid_http_method():
    response = client.post("/api/v1/health")

    assert response.status_code == 405
