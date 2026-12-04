from fastapi.testclient import TestClient

from book_reviews.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"Hello": "World"}


def test_predict_positive_review():
    payload = {"text": "awesome story love it", "rating": 5}
    response = client.post("/predict", json=payload)
    assert response.status_code == 200
    body = response.json()
    assert body["sentiment"] in {"positive", "negative"}
    assert 0.0 <= body["confidence"] <= 1.0


def test_predict_rejects_zero_rating():
    payload = {"text": "awesome story love it", "rating": 0}
    response = client.post("/predict", json=payload)
    assert response.status_code == 422


def test_current_time_endpoint():
    response = client.get("/current-time")
    assert response.status_code == 200
    assert response.json().get("current_time")
