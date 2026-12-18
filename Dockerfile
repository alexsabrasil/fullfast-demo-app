FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    APP_RUNTIME=Docker

WORKDIR /app

RUN groupadd --gid 10001 fullfast \
    && useradd --uid 10001 \
       --gid fullfast \
       --no-create-home \
       --shell /usr/sbin/nologin fullfast

COPY requirements.txt .

RUN python -m pip install --no-cache-dir -r requirements.txt

COPY --chown=10001:10001 app.py .
COPY --chown=10001:10001 templates/ templates/
COPY --chown=10001:10001 static/ static/

USER 10001:10001

EXPOSE 3000

HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:3000/health', timeout=3)" || exit 1

CMD ["gunicorn", "--bind", "0.0.0.0:3000", "--workers", "2", "--access-logfile", "-", "--error-logfile", "-", "app:app"]
