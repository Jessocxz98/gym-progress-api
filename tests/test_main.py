from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_create_lift():
    response = client.post(
        "/lifts", 
        json={
            "exercise": "leg_press",
            "weight": 130.0,
            "reps": 10
        }
    )

    assert response.status_code == 200
    assert response.json()["exercise"] == "leg_press"
    assert response.json()["weight"] == 130.0
    assert response.json()["reps"] == 10