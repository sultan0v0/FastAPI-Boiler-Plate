FROM python:3.14.4-alpine3.23 AS builder

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    UV_PROJECT_ENVIRONMENT="/venv" \
    UV_COMPILE_BYTECODE=1 \
    PATH="/venv/bin:$PATH"

WORKDIR /application

COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/

COPY pyproject.toml uv.lock ./

RUN uv sync --frozen --no-dev --no-install-project

COPY application .
RUN uv sync --frozen --no-dev

# --- RUNNER ---
FROM python:3.14.4-alpine3.23 AS runner

ENV PYTHONUNBUFFERED=1 \
    PATH="/venv/bin:$PATH"

WORKDIR /application

RUN addgroup -S appgroup && adduser -S sultan -G appgroup


COPY --from=builder /venv /venv
COPY --from=builder /application /application

USER sultan

CMD ["python", "-m", "app.main"]
