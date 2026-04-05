from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200


def test_create_user():
    response = client.post("/users", json={
        "name": "Test",
        "email": "test@test.com",
        "password": "1234",
        "role": "admin"
    })
    assert response.status_code == 200