.PHONY: default
check: lint format types

.PHONY: lint
lint:
	ruff check --output-format=full .

.PHONY: format
format:
	ruff format --check .

.PHONY: types
types:
	mypy .
