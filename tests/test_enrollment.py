from fastapi.testclient import TestClient
from services.enrollment.main import app

client = TestClient(app)

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "enrollment"}

def test_create_enrollment():
    payload = {"user_id": "u-101", "plan_id": "health-gold"}
    response = client.post("/enrollments", json=payload)
    assert response.status_code == 201
    assert response.json()["status"] == "enrolled"
