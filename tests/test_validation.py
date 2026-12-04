import pytest

from book_reviews.validation import InvalidReviewError, validate_review

VALID = {"text": "great book fast delivery", "rating": 5}


def test_valid_review_passes():
    validate_review(VALID)  # should not raise


def test_missing_field_raises():
    with pytest.raises(InvalidReviewError):
        validate_review({"text": "no rating here"})


def test_empty_text_raises():
    with pytest.raises(InvalidReviewError, match="cannot be empty"):
        validate_review({**VALID, "text": "   "})


def test_negative_rating_raises():
    with pytest.raises(InvalidReviewError):
        validate_review({**VALID, "rating": -1})


def test_zero_rating_raises():
    with pytest.raises(InvalidReviewError):
        validate_review({**VALID, "rating": 0})


def test_rating_above_max_raises():
    with pytest.raises(InvalidReviewError):
        validate_review({**VALID, "rating": 99})
