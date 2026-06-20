FROM python:3.9-slim

WORKDIR /app

COPY pyproject.toml poetry.lock ./

RUN pip install poetry && \
    poetry config virtualenvs.create false && \
    poetry install --no-interaction --no-ansi

COPY src/ ./src/

CMD ["uvicorn", "cortex.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]