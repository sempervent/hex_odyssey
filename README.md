# Hex Grid Oracle

A minimal, eerie Pygame strategy game where you navigate a hex grid that slowly corrupts over time. Stabilize threatened cells and watch as corruption spreads organically across the grid.

## Features

- **Dynamic Hex Grid**: Watch cells transition between Normal, Risk, and Corrupted states
- **Corruption Mechanics**: Corruption spreads naturally from corrupted neighbors
- **Player Actions**: Move across the grid and stabilize cells to prevent corruption
- **Minimal Aesthetic**: Clean, focused visual design
- **Real-time Simulation**: Watch the grid evolve as corruption spreads

## Quick Start

### Prerequisites

- Python 3.11 or 3.12
- [uv](https://github.com/astral-sh/uv) - Fast Python package installer

### Installation

```bash
# Install dependencies
uv sync

# Run the game
uv run hex-oracle
```

Or use the Makefile:

```bash
make dev
```

## Controls

- **WASD** or **Arrow Keys**: Move between adjacent hex cells
- **Q/E**: Move diagonally (hex neighbors)
- **SPACE**: Stabilize current cell (reduces corruption, costs energy)
- **ESC**: Quit the game

## Development

### Running Tests

```bash
uv run pytest
# or
make test
```

### Linting and Type Checking

```bash
# Lint
uv run ruff check .
# or
make lint

# Type check
uv run mypy src/
# or
make type-check

# Run all checks
make check
```

### Documentation

Serve documentation locally:

```bash
uv run mkdocs serve
# or
make docs-serve
```

Build documentation:

```bash
uv run mkdocs build
# or
make docs-build
```

## Project Structure

```
hex_odyssey/
├── src/hex_oracle/      # Main game package
├── tests/               # Test suite
├── docs/                # Documentation
├── pyproject.toml       # Project configuration
└── README.md
```

## Documentation

Full documentation is available in the `docs/` directory:

- [Getting Started](docs/getting-started.md) - Setup and installation
- [Gameplay](docs/gameplay.md) - Game mechanics and strategy
- [Development](docs/development.md) - Development setup and guidelines
- [Architecture](docs/architecture.md) - System architecture and design

## Requirements

- Python >=3.11,<3.13
- pygame >=2.5.0

See `pyproject.toml` for full dependency list.

## License

MIT License - see [LICENSE](LICENSE) file for details.
