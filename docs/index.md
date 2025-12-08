# Hex Grid Oracle

Hex Grid Oracle is a minimal, eerie strategy game built with Pygame. Navigate a hex grid that slowly corrupts over time, stabilize threatened cells, and watch as corruption spreads from neighbor to neighbor.

## Core Mechanics

The game takes place on a hex grid where each cell exists in one of three states:

- **Normal**: Healthy cells that maintain stability
- **Risk**: Cells showing signs of corruption, vulnerable to further decay
- **Corrupted**: Fully corrupted cells that spread decay to their neighbors

As time passes, cells naturally degrade and corruption spreads. Your goal is to stabilize threatened areas before the entire grid succumbs to corruption.

## Features

- **Dynamic Hex Grid**: Watch as cells transition between states based on corruption mechanics
- **Player Movement**: Navigate the grid using WASD or arrow keys
- **Stabilization**: Use energy to stabilize cells and reduce corruption
- **Real-time Corruption**: Corruption spreads organically from corrupted neighbors
- **Minimal Aesthetic**: Clean, eerie visual design focused on the grid

## Quick Start

```bash
# Install dependencies
uv sync

# Run the game
uv run hex-oracle
```

See [Getting Started](getting-started.md) for detailed setup instructions.
