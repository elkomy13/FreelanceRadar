
FROM ghcr.io/astral-sh/uv:0.6.14-python3.12-bookworm

WORKDIR /app

ENV PATH="/app/.venv/bin:$PATH" \
    UV_PROJECT_ENVIRONMENT=/app/.venv \
    UV_HTTP_TIMEOUT=10000 \
    PYTHONUNBUFFERED=1 \
    HOME=/home/app \
    XDG_DATA_HOME=/home/app/.local/share \
    XDG_CACHE_HOME=/home/app/.cache

# System dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    libavif-dev \
    pkg-config \
    libjpeg-dev \
    gcc \
    unzip \
    zip \
    python3-dev \
    libxml2-dev \
    libxslt1-dev \
    libffi-dev \
    curl \
    unixodbc \
    unixodbc-dev \
    ca-certificates \
    gnupg \
    && rm -rf /var/lib/apt/lists/*

# Microsoft ODBC repository
RUN curl -fsSL https://packages.microsoft.com/keys/microsoft.asc \
    | gpg --dearmor -o /usr/share/keyrings/microsoft-prod.gpg

RUN echo "deb [arch=amd64,arm64 signed-by=/usr/share/keyrings/microsoft-prod.gpg] https://packages.microsoft.com/debian/12/prod bookworm main" \
    > /etc/apt/sources.list.d/mssql-release.list

# Microsoft ODBC Driver
RUN apt-get update && ACCEPT_EULA=Y apt-get install -y \
    msodbcsql18 \
    && rm -rf /var/lib/apt/lists/*

# Copy dependency files
COPY backend/src/pyproject.toml backend/src/uv.lock ./

# Install dependencies
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --no-dev --no-install-project

# Copy application
COPY backend/src/ /app/backend/src/

# Create writable application directories
RUN mkdir -p \
    /home/app/.local/share \
    /home/app/.cache \
    /app/backend/src \
    && chown -R 1001:1001 /home/app /app/backend/src

# Run as non-root user
USER 1001:1001

WORKDIR /app/backend/src

EXPOSE 8007

CMD ["python", "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8007", "--workers", "1"]
