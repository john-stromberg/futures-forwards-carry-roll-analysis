.PHONY: install test lint

install:
	poetry install

test:
	poetry run pytest

lint:
	poetry run ruff check .
	poetry run black --check .
