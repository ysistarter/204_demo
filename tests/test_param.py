# tests/test_integration.py

import pytest
from fastapi.testclient import TestClient

from main import app


client = TestClient(app)


@pytest.mark.parametrize(
    "item_id, q, expected_response",
    [
        (1, None, {"item_id": 1, "q": None}),
        (5, None, {"item_id": 5, "q": None}),
        (10, "test", {"item_id": 10, "q": "test"}),
        (25, "hello", {"item_id": 25, "q": "hello"}),
    ]
)
def test_read_item_parameterized(item_id, q, expected_response):

    url = f"/items/{item_id}"

    if q is not None:
        url += f"?q={q}"

    response = client.get(url)

    assert response.status_code == 200
    assert response.json() == expected_response


@pytest.mark.parametrize(
    "url, expected_response",
    [
        (
            "/items/1",
            {"item_id": 1, "q": None}
        ),
        (
            "/items/5",
            {"item_id": 5, "q": None}
        ),
        (
            "/items/10?q=test",
            {"item_id": 10, "q": "test"}
        ),
        (
            "/items/25?q=hello",
            {"item_id": 25, "q": "hello"}
        ),
    ]
)
def test_read_item(url, expected_response):
    response = client.get(url)

    assert response.status_code == 200
    assert response.json() == expected_response



@pytest.mark.parametrize(
    "url",
    [
        "/items/abc",
        "/items/hello",
        "/items/1.5",
    ]
)
def test_read_item_rejects_invalid_item_id(url):
    response = client.get(url)

    assert response.status_code == 422


