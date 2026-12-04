import pytest

from book_reviews.utils import add




@pytest.fixture
def add_case_factory():
    def create_case(a, b, expected):
        return {"a": a, "b": b, "expected": expected}

    return create_case


def test_add_with_fixture_factory(add_case_factory):
    case_1 = add_case_factory(a=2, b=3, expected=5)
    case_2 = add_case_factory(a=10, b=5, expected=15)

    assert add(case_1["a"], case_1["b"]) == case_1["expected"]
    assert add(case_2["a"], case_2["b"]) == case_2["expected"]


@pytest.fixture
def valid_review():
    return {"text": "great book fast delivery", "rating": 5}


def test_valid_review_passes(valid_review):
    validate_review(valid_review)

def test_add():
    assert add(2, 3) == 5



@pytest.mark.slow
def test_add_large_numbers():
    assert add(10**6, 10**6) == 2 * 10**6


def test_add_rejects_strings():
    with pytest.raises(ValueError):
        add("word", 2)


def test_add_error_message():
    with pytest.raises(ValueError, match="must be numeric"):
        add("word", 2)
