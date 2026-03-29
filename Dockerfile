FROM python:3.11-slim

# Install system dependencies for pandas/numpy/scipy compilation
RUN apt-get update && apt-get install -y \
    build-essential \
    gcc \
    g++ \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copy dependency files first for better Docker layer caching
COPY pyproject.toml .
COPY README.md .
COPY src/ ./src/

# Install ALL dependencies from pyproject.toml (includes a2a-sdk + ML libs)
RUN pip install --no-cache-dir -e .

ENV PYTHONUNBUFFERED=1

EXPOSE 5000

CMD ["python", "-m", "src", "--host", "0.0.0.0", "--port", "5000"]