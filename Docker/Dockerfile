FROM ghcr.io/astral-sh/uv:0.6.14-python3.10-bookworm

WORKDIR /app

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

# Add Microsoft repository
RUN curl -fsSL https://packages.microsoft.com/keys/microsoft.asc \
    | gpg --dearmor -o /usr/share/keyrings/microsoft-prod.gpg

RUN echo "deb [arch=amd64,arm64 signed-by=/usr/share/keyrings/microsoft-prod.gpg] https://packages.microsoft.com/debian/12/prod bookworm main" \
    > /etc/apt/sources.list.d/mssql-release.list

# Install Microsoft ODBC Driver 18
RUN apt-get update && ACCEPT_EULA=Y apt-get install -y \
    msodbcsql18 \
    && rm -rf /var/lib/apt/lists/*

COPY src/pyproject.toml src/uv.lock* ./

ENV UV_HTTP_TIMEOUT=10000

COPY src/pyproject.toml src/uv.lock* ./

ENV UV_HTTP_TIMEOUT=10000

RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --no-dev

COPY src/ /app/src/

WORKDIR /app/src

EXPOSE 8006

CMD ["python", "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8006", "--workers", "1"]

       

