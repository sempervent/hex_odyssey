# Getting Started

This guide will help you set up and run Hex Grid Oracle on your system.

## Prerequisites

- Python 3.11 or 3.12
- [uv](https://github.com/astral-sh/uv) - Fast Python package installer and resolver

### Installing uv

If you don't have `uv` installed, you can install it using one of these methods:

**Using curl:**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Using pip:**
```bash
pip install uv
```

**Using homebrew (macOS):**
```bash
brew install uv
```

For other installation methods, see the [uv documentation](https://github.com/astral-sh/uv).

## Installation

1. Clone or navigate to the repository:
   ```bash
   cd hex_odyssey
   ```

2. Sync dependencies with uv:
   ```bash
   uv sync
   ```

   This will:
   - Create a virtual environment (if needed)
   - Install all project dependencies (including pygame)
   - Install development dependencies (pytest, ruff, mypy, mkdocs)

## Running the Game

Once dependencies are installed, you can run the game using:

```bash
uv run hex-oracle
```

Or alternatively:

```bash
uv run python -m hex_oracle
```

## Controls

- **WASD** or **Arrow Keys**: Move player between adjacent hex cells
- **Q/E**: Move diagonally (hex neighbors)
- **SPACE**: Stabilize the current hex cell (reduces corruption, costs energy)
- **ESC**: Quit the game

## Running Tests

To run the test suite:

```bash
uv run pytest
```

To run tests with verbose output:

```bash
uv run pytest -v
```

## Development Tools

### Linting

Run the linter:

```bash
uv run ruff check .
```

Auto-fix linting issues:

```bash
uv run ruff check --fix .
```

### Type Checking

Run mypy:

```bash
uv run mypy src/
```

## Documentation

To serve the documentation locally:

```bash
uv run mkdocs serve
```

Then open http://127.0.0.1:8000 in your browser.

To build the documentation:

```bash
uv run mkdocs build
```

The built documentation will be in the `site/` directory.

## Troubleshooting

### Pygame not found

If you encounter errors about pygame, ensure you've run `uv sync` and are using `uv run` to execute commands.

### Display issues

If the game window doesn't appear or has rendering issues:
- Ensure you have a display server running (X11, Wayland, etc.)
- On macOS, ensure you're running in a terminal that supports GUI applications
- Check that pygame is properly installed: `uv run python -c "import pygame; print(pygame.version.ver)"`
