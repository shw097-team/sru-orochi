FROM python:3.12-slim

WORKDIR /app

ENV HOME=/home/appuser \
    PIP_NO_INPUT=1 \
    PYTHONUNBUFFERED=1

RUN groupadd -r appuser && useradd -r -g appuser appuser

COPY pyproject.toml Makefile README.md LICENSE ./
COPY src ./src
COPY tests ./tests
COPY scripts ./scripts
COPY docs ./docs

RUN python -m pip install --upgrade pip setuptools wheel && \
    python -m pip install -e . && \
    chown -R appuser:appuser /app

USER appuser

CMD ["/bin/bash"]
