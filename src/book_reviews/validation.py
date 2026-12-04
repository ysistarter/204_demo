"""Domain validation for submitted book reviews."""

RATING_MIN = 1
RATING_MAX = 5
REQUIRED_FIELDS = ("text", "rating")


class InvalidReviewError(ValueError):
    """Raised when a submitted review fails domain validation."""


def validate_review(review: dict) -> None:
    """Ensure a review has all required fields and a plausible rating."""
    missing = [f for f in REQUIRED_FIELDS if f not in review]
    if missing:
        raise InvalidReviewError(f"Missing required fields: {missing}")

    if not review["text"].strip():
        raise InvalidReviewError("Review text cannot be empty.")

    rating = review["rating"]
    if rating < RATING_MIN:
        raise InvalidReviewError(
            f"rating must be between {RATING_MIN} and {RATING_MAX}, got {rating}"
        )
    if rating > RATING_MAX:
        raise InvalidReviewError(
            f"rating must be between {RATING_MIN} and {RATING_MAX}, got {rating}"
        )
