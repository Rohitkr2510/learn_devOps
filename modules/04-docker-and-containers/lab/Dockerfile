# Multi-stage hardened Dockerfile for the learn_devOps FastAPI Task API.
# Build from the repository root:
#   docker build -f modules/04-docker-and-containers/lab/Dockerfile -t learn-devops-api:local .

# --- Stage 1: builder (installs runtime dependencies into /install) ---
FROM python:3.12-slim-trixie AS builder

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /build
COPY app/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

# --- Stage 2: runtime (minimal image, non-root user, healthcheck) ---
FROM python:3.12-slim-trixie AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Create a dedicated non-root system user/group with explicit numeric UID/GID 10001
# (satisfies Hadolint DL3066 AND Kubernetes runAsNonRoot: true in Module 08!)
RUN groupadd --system --gid 10001 appuser \
    && useradd --system --uid 10001 --gid 10001 --home-dir /app --no-create-home appuser

# Copy pre-installed runtime dependencies from the builder stage
COPY --from=builder /install /usr/local

# Copy only the runtime application source files (no tests, no .venv, no dev tools)
COPY --chown=10001:10001 app/__init__.py app/main.py ./app/

USER 10001:10001

EXPOSE 8000

HEALTHCHECK --interval=10s --timeout=3s --start-period=5s --retries=3 \
    CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=2).read()"]

# Production mode: NO --reload flag!
CMD ["python", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
