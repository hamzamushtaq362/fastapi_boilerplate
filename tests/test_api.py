from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()


def test_health_check():
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_create_and_get_item():
    payload = {"title": "Keyboard", "description": "Mechanical", "price": 89.5}
    create_res = client.post("/api/v1/items", json=payload)
    assert create_res.status_code == 201
    created = create_res.json()
    assert created["title"] == "Keyboard"

    get_res = client.get(f"/api/v1/items/{created['id']}")
    assert get_res.status_code == 200
    assert get_res.json()["id"] == created["id"]
