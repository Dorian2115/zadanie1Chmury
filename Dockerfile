FROM python:3.14-alpine AS builder

WORKDIR /app
COPY requirements.txt .

RUN --mount=type=cache,target=/root/.cache/pip \
    pip install --user --no-warn-script-location -r requirements.txt

FROM python:3.11-alpine

LABEL org.opencontainers.image.authors="Dominik Długołencki"
LABEL org.opencontainers.image.title="Aplikacja Pogodowa"
LABEL org.opencontainers.image.source=""

COPY --from=builder /root/.local /root/.local
WORKDIR /app
COPY app.py .

ENV PATH=/root/.local/bin:$PATH
ENV PORT=8080

HEALTHCHECK --interval=30s --timeout=5s --start-period=10s --retries=3 \
  CMD wget --no-verbose --tries=1 --spider http://localhost:${PORT}/health || exit 1

EXPOSE ${PORT}

CMD ["python", "app.py"]
