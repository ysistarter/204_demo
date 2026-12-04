# ---------- shared base: dependencies + application code ----------
FROM python:3.14-slim AS base

# Install uv from the official binary image.
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

# Copy dependency metadata first so this layer caches across code edits.
COPY pyproject.toml uv.lock README.md ./

# Third-party dependencies only. --no-install-project is required because
# src/ has not been copied in yet.
RUN uv sync --frozen --no-dev --no-install-project

# Now the source and the trained model artifact.
COPY src/ src/
COPY models/ models/

# Install our own package into the already-populated venv.
RUN uv sync --frozen --no-dev

# Call venv binaries directly; `uv run` would attempt a network re-sync.
ENV PATH="/app/.venv/bin:$PATH"

# ---------- test image: adds dev dependencies and the test suite ----------
FROM base AS test
RUN uv sync --frozen
COPY tests/ tests/
CMD ["pytest", "-v"]

# ---------- production image: no pytest, no tests ----------
FROM base AS runtime
EXPOSE 8000
CMD ["uvicorn", "book_reviews.main:app", "--host", "0.0.0.0", "--port", "8000"]
