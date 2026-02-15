# --- Stage 1: Builder ---
FROM python:3.9-slim as builder

WORKDIR /build

# Install poetry
RUN pip install --no-cache-dir poetry

# Copy dependency files
COPY pyproject.toml poetry.lock ./

# Install dependencies (no-root because we are not a package)
RUN poetry config virtualenvs.create false \
    && poetry install --no-root --no-interaction --no-ansi

# Create model cache directory
ENV HF_HOME=/app/model_cache
RUN mkdir -p $HF_HOME

# Pre-download the model into the image
RUN python -c "from transformers import AutoTokenizer, AutoModelForCausalLM; \
    AutoTokenizer.from_pretrained('gpt2'); \
    AutoModelForCausalLM.from_pretrained('gpt2')"

# --- Stage 2: Final Image ---
FROM python:3.9-slim

WORKDIR /app

# Copy installed packages from builder
COPY --from=builder /usr/local/lib/python3.9/site-packages /usr/local/lib/python3.9/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin
# Copy the downloaded model cache
COPY --from=builder /app/model_cache /app/model_cache

# Copy application code
COPY ./app ./app

# Set environment variables
ENV PYTHONPATH=/app
ENV HF_HOME=/app/model_cache

# Run the application
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8080"]