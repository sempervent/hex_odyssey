# Development

This document describes the development setup, project structure, and coding conventions for Hex Grid Oracle.

## Project Structure

```
hex_odyssey/
├── src/
│   └── hex_oracle/          # Main game package
│       ├── __init__.py
│       ├── __main__.py      # Entry point
│       ├── config.py        # Configuration constants
│       ├── game.py          # Main game loop
│       ├── grid.py          # Hex grid management
│       ├── hex_cell.py      # Individual cell logic
│       ├── player.py        # Player mechanics
│       ├── states.py        # Game state management
│       └── ui.py            # UI rendering helpers
├── tests/                   # Test suite
│   ├── __init__.py
│   └── test_grid.py         # Grid functionality tests
├── docs/                    # Documentation source
├── pyproject.toml           # Project configuration
├── uv.lock                  # Dependency lock file
└── README.md
```

## Coding Conventions

### Type Hints

The project uses Python type hints throughout. All function parameters and return types should be annotated:

```python
def example_function(param: int) -> bool:
    return param > 0
```

### Code Style

- Follow PEP 8 style guidelines
- Use `ruff` for linting and formatting
- Maximum line length: 100 characters
- Use descriptive variable and function names

### Import Organization

Imports should be organized as:
1. Standard library imports
2. Third-party imports
3. Local application imports

Example:
```python
import math
from typing import Iterator

import pygame

from .config import SCREEN_WIDTH
```

## Development Workflow

### Setting Up

1. Install uv (see [Getting Started](getting-started.md))
2. Sync dependencies: `uv sync`
3. Run the game: `uv run hex-oracle`

### Running Tests

```bash
# Run all tests
uv run pytest

# Run with verbose output
uv run pytest -v

# Run specific test file
uv run pytest tests/test_grid.py
```

### Linting

```bash
# Check for issues
uv run ruff check .

# Auto-fix issues
uv run ruff check --fix .

# Format code
uv run ruff format .
```

### Type Checking

```bash
uv run mypy src/
```

## Adding New Features

### Adding a New Module

1. Create the module file in `src/hex_oracle/`
2. Add appropriate imports and exports
3. Update relevant documentation
4. Add tests if applicable

### Modifying Game Mechanics

- Configuration values should go in `config.py`
- Game loop logic belongs in `game.py`
- Cell-specific logic goes in `hex_cell.py`
- Grid management stays in `grid.py`

## Testing Guidelines

- Write tests for core functionality (grid, cells, corruption mechanics)
- Use pytest fixtures for common setup
- Keep tests focused and independent
- Test edge cases and boundary conditions

Example test structure:
```python
def test_feature_name():
    """Test description."""
    # Arrange
    setup_code()
    
    # Act
    result = function_under_test()
    
    # Assert
    assert result == expected_value
```

## Documentation

- Update relevant docs when adding features
- Keep docstrings clear and concise
- Use Google-style docstrings for functions and classes
- Update `CHANGELOG.md` for significant changes

## Dependencies

### Runtime Dependencies

- `pygame>=2.5.0`: Game engine and rendering

### Development Dependencies

- `pytest>=8.0.0`: Testing framework
- `ruff>=0.6.0`: Linting and formatting
- `mypy>=1.10.0`: Static type checking
- `mkdocs>=1.5.0`: Documentation generation
- `mkdocs-material>=9.5.0`: Documentation theme

## Building and Distribution

The project uses `uv` for dependency management. To build a distributable package:

```bash
# Install build tools
uv pip install build

# Build the package
uv run python -m build
```

## Contributing

1. Create a feature branch
2. Make your changes
3. Run tests: `uv run pytest`
4. Run linter: `uv run ruff check .`
5. Update documentation as needed
6. Submit a pull request

