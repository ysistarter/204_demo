from datetime import UTC, datetime, timedelta

from pytest import approx

from book_reviews.helpers import current_time


def test_current_time_is_recent():
    assert approx(datetime.now(UTC), abs=timedelta(seconds=1)) == current_time()


def test_current_time_is_timezone_aware():
    assert current_time().tzinfo is not None
