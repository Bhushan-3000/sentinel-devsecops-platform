# --- Stage 1: Builder ---
FROM python:3.12-slim AS builder

WORKDIR /build

COPY app/requirements.txt .
# Install packages into a custom directory (/install) so we can copy them cleanly
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt


# --- Stage 2: Final Production Image ---
FROM python:3.12-slim

# Create a non-root user for security
RUN useradd --create-home appuser

WORKDIR /app

# Copy only the installed dependencies from the builder stage
COPY --from=builder /install /usr/local

# Copy application code
COPY app/main.py .

# Change ownership to non-root user
RUN chown -R appuser:appuser /app

USER appuser

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]