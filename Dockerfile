FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app

COPY requirements.txt .

RUN python -m pip install \
    --no-cache-dir \
    -r requirements.txt

RUN useradd \
    --create-home \
    --user-group \
    --uid 10001 \
    appuser

COPY --chown=appuser:appuser backend/ ./backend/
COPY --chown=appuser:appuser ai/ ./ai/
COPY --chown=appuser:appuser frontend/ ./frontend/
COPY --chown=appuser:appuser data/ ./data/
COPY --chown=appuser:appuser models/ ./models/
COPY --chown=appuser:appuser reports/ ./reports/

COPY --chown=appuser:appuser \
    .streamlit/config.toml \
    ./.streamlit/config.toml

COPY --chown=appuser:appuser start.sh .

USER appuser

ENV API_HOST=0.0.0.0 \
    UI_HOST=0.0.0.0

EXPOSE 8000 8501

CMD ["bash", "start.sh"]