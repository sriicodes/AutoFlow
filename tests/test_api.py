
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_home_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    assert "Business Automation System" in response.text


def test_invalid_category():
    response = client.post("/orders", json={
        "product": "Toy",
        "category": "Unknown",
        "quantity": 2,
        "unit_price": 100
    })

    assert response.status_code == 400


def test_zero_quantity():
    response = client.post("/orders", json={
        "product": "Laptop",
        "category": "Electronics",
        "quantity": 0,
        "unit_price": 50000
    })

    assert response.status_code == 400


def test_negative_price():
    response = client.post("/orders", json={
        "product": "Laptop",
        "category": "Electronics",
        "quantity": 2,
        "unit_price": -500
    })

    assert response.status_code == 400


def test_missing_product():
    response = client.post("/orders", json={
        "category": "Electronics",
        "quantity": 2,
        "unit_price": 50000
    })

    assert response.status_code == 422
