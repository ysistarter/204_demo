import pytest
from fastapi.testclient import TestClient

import main
from main import app


client = TestClient(app)




from unittest.mock import MagicMock

from main import calculate_total


def test_read_item_with_mocked_source(monkeypatch):

    def fake_get_item_source():
        return "mocked database"

    monkeypatch.setattr(
        main,
        "read_item",
        fake_get_item_source
    )

    response = client.get("/items/5")

    assert response.status_code == 200

    assert response.json() == {
        "item_id": 5,
        "q": None
    }




def test_calculate_total_with_magic_mock():

    mock_calculator = MagicMock()

    mock_calculator.add.return_value = 10

    result = calculate_total(
        mock_calculator,
        4,
        6
    )

    assert result == 10

    mock_calculator.add.assert_called_once_with(
        4,
        6
    )