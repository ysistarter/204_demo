"""Small helpers that are easy to unit test in isolation."""

from datetime import UTC, datetime


def current_time():
    """Return the current time as a timezone-aware UTC datetime."""
    return datetime.now(UTC)
