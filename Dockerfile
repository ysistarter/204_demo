FROM python:3.14-slim

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /code

COPY pyproject.toml uv.lock README.md ./

RUN uv sync --locked

COPY main.py ./
COPY tests/ ./tests/

CMD ["uv", "run", "fastapi", "run", "main.py", "--port", "80"]
