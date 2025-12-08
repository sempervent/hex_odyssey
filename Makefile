.PHONY: dev test docs-serve docs-build check lint type-check

# Run the game
dev:
	uv run hex-oracle

# Run tests
test:
	uv run pytest

# Serve documentation locally
docs-serve:
	uv run mkdocs serve

# Build documentation
docs-build:
	uv run mkdocs build

# Run linter
lint:
	uv run ruff check .

# Run type checker
type-check:
	uv run mypy src/

# Run all checks
check: lint type-check test

