from fastapi.testclient import TestClient

from src.main import app


client = TestClient(app)


def test_home():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "AI Text Analyzer is running"
    }


def test_analyze_text():
    response = client.post(
        "/analyze",
        json={"text": "I love this product!"}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["input_text"] == "I love this product!"
    assert "sentiment" in data
    assert "confidence" in data


def test_analyze_empty_text():
    response = client.post(
        "/analyze",
        json={"text": "   "}
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Text cannot be empty"