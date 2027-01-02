FROM mcr.microsoft.com/playwright/python:v1.66.1-noble

WORKDIR /book-club

RUN pip install poetry

COPY pyproject.toml poetry.lock ./
RUN poetry config virtualenvs.create false \
    && poetry install --no-root --no-interaction --no-ansi

COPY . .
RUN chown -R pwuser:pwuser /book-club
USER pwuser

CMD ["pytest"]
