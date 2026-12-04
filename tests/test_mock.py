from fastapi.testclient import TestClient

from book_reviews import main
from book_reviews.main import app

client = TestClient(app)


from unittest.mock import MagicMock

from book_reviews.utils import calculate_total


def test_calculate_total_with_magic_mock():
    mock_calculator = MagicMock()
    mock_calculator.add.return_value = 10

    result = calculate_total(mock_calculator, 4, 6)

    assert result == 10
    mock_calculator.add.assert_called_once_with(4, 6)


def test_patching_the_collaborator_works(monkeypatch):
    """Patch the name the handler resolves when it runs."""

    def fake_predict_sentiment(bundle, text):
        return {"sentiment": "mocked", "confidence": 1.0}

    monkeypatch.setattr(main, "predict_sentiment", fake_predict_sentiment)

    response = client.post("/predict", json={"text": "awesome story", "rating": 5})

    assert response.status_code == 200
    assert response.json() == {"sentiment": "mocked", "confidence": 1.0}
    print("\nPATCHED THE COLLABORATOR ->", response.json())

def test_patching_the_route_handler_does_nothing(monkeypatch):
    """Looks right. Does nothing. Passes anyway."""

    def fake_predict(review):
        return {"sentiment": "mocked", "confidence": 1.0}

    monkeypatch.setattr(main, "predict", fake_predict)

    response = client.post("/predict", json={"text": "awesome story", "rating": 5})

    assert response.status_code == 200
    print("\nPATCHED THE HANDLER ->", response.json())
