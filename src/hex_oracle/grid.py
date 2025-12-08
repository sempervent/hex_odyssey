"""Hex grid management and coordinate conversion."""

import math
import random
from typing import Iterator

from .config import (
    GRID_COLS,
    GRID_ROWS,
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    HEX_RADIUS,
    HEX_WIDTH,
    HEX_HEIGHT,
    HEX_HORIZ_SPACING,
    HEX_VERT_SPACING,
    PICKUP_MAX_ACTIVE,
    PICKUP_SPAWN_INTERVAL_TICKS,
    PICKUP_SPAWN_CHANCE,
    ENERGY_PICKUP_VALUES,
)
from .hex_cell import HexCell, CellState
from .pickups import EnergyPickup


class Grid:
    """Manages the hex grid and coordinate conversions."""

    def __init__(self):
        """Initialize the hex grid."""
        self.cells: dict[tuple[int, int], HexCell] = {}
        self.pickups: list[EnergyPickup] = []
        self._spawn_counter = 0  # Tick counter for spawn intervals
        self._build_grid()
        self._calculate_grid_bounds()

    def _build_grid(self) -> None:
        """Build the initial hex grid with rectangular layout."""
        for r in range(GRID_ROWS):
            for q in range(GRID_COLS):
                # Rectangular grid: every row has the same number of columns
                cell = HexCell(q, r, value=random.randint(50, 80))
                self.cells[(q, r)] = cell
    
    def _calculate_grid_bounds(self) -> None:
        """Calculate grid dimensions and centering offsets."""
        # For pointy-topped hexes with axial coordinates, rows are offset horizontally
        # Find the actual bounding box by checking all hex positions
        min_x = float('inf')
        max_x = float('-inf')
        min_y = float('inf')
        max_y = float('-inf')
        
        for r in range(GRID_ROWS):
            for q in range(GRID_COLS):
                x, y = self._hex_to_pixel_local(q, r)
                min_x = min(min_x, x)
                max_x = max(max_x, x)
                min_y = min(min_y, y)
                max_y = max(max_y, y)
        
        # Add hex radius for full hex bounds
        self.grid_pixel_width = (max_x - min_x) + HEX_WIDTH
        self.grid_pixel_height = (max_y - min_y) + HEX_HEIGHT
        
        # Calculate offsets to center the grid
        # The offset accounts for the leftmost/topmost hex position
        self.offset_x = (SCREEN_WIDTH - self.grid_pixel_width) / 2.0 - min_x + HEX_RADIUS
        self.offset_y = (SCREEN_HEIGHT - self.grid_pixel_height) / 2.0 - min_y + HEX_RADIUS

    def get_neighbors(self, cell: HexCell) -> list[HexCell]:
        """Get neighboring cells for a given cell.

        Args:
            cell: The cell to get neighbors for

        Returns:
            List of neighboring cells
        """
        neighbors = []
        q, r = cell.q, cell.r

        # Hex neighbors in axial coordinates
        directions = [
            (1, 0), (1, -1), (0, -1),
            (-1, 0), (-1, 1), (0, 1)
        ]

        for dq, dr in directions:
            nq, nr = q + dq, r + dr
            if (nq, nr) in self.cells:
                neighbors.append(self.cells[(nq, nr)])

        return neighbors

    def update(self) -> None:
        """Update all cells in the grid."""
        # Create a snapshot of neighbors to avoid updating during iteration
        cell_neighbors = {
            cell: self.get_neighbors(cell) for cell in self.cells.values()
        }

        for cell, neighbors in cell_neighbors.items():
            cell.update(neighbors)
    
    def get_random_spawn_location(self) -> tuple[int, int] | None:
        """Return (q, r) for a random hex suitable for a pickup, or None if none found.
        
        Rules:
        - Choose hexes that are currently NOT corrupted (state: normal or risk)
        - Do not spawn on a hex that already has a pickup
        
        Returns:
            (q, r) coordinates or None
        """
        candidates: list[tuple[int, int]] = []
        
        for (q, r), cell in self.cells.items():
            if cell.state == CellState.CORRUPTED:
                continue
            
            if any(p.q == q and p.r == r for p in self.pickups):
                continue
            
            candidates.append((q, r))
        
        if not candidates:
            return None
        
        return random.choice(candidates)
    
    def update_pickups(self) -> None:
        """Attempt to spawn new pickups based on spawn rules."""
        # Do nothing if we already have too many active
        if len(self.pickups) >= PICKUP_MAX_ACTIVE:
            return
        
        self._spawn_counter += 1
        
        if self._spawn_counter < PICKUP_SPAWN_INTERVAL_TICKS:
            return
        
        # Reset counter and roll chance
        self._spawn_counter = 0
        
        if random.random() > PICKUP_SPAWN_CHANCE:
            return
        
        location = self.get_random_spawn_location()
        if location is None:
            return
        
        q, r = location
        value = random.choice(ENERGY_PICKUP_VALUES)
        self.pickups.append(EnergyPickup(q=q, r=r, value=value))

    def iter_cells(self) -> Iterator[HexCell]:
        """Iterate over all cells in the grid.

        Yields:
            HexCell instances
        """
        yield from self.cells.values()

    def get_cell(self, q: int, r: int) -> HexCell | None:
        """Get cell at specified coordinates.

        Args:
            q: Axial coordinate q
            r: Axial coordinate r

        Returns:
            HexCell or None if not found
        """
        return self.cells.get((q, r))

    def _hex_to_pixel_local(self, q: int, r: int) -> tuple[float, float]:
        """Convert hex coordinates to local pixel coordinates (without centering offset).
        
        Args:
            q: Axial coordinate q (column)
            r: Axial coordinate r (row)

        Returns:
            (x, y) local pixel coordinates
        """
        # Pointy-topped hex geometry with axial coordinates
        # Standard formula: x = size * sqrt(3) * (q + r/2), y = size * 3/2 * r
        x = HEX_RADIUS * math.sqrt(3) * (q + r / 2.0)
        y = HEX_RADIUS * (3.0 / 2.0 * r)
        return (x, y)
    
    def hex_to_pixel(self, q: int, r: int) -> tuple[float, float]:
        """Convert hex coordinates to pixel coordinates.
        
        Uses pointy-topped axial coordinates (q, r) for hexes.
        The grid is centered on the screen.

        Args:
            q: Axial coordinate q (column)
            r: Axial coordinate r (row)

        Returns:
            (x, y) pixel coordinates
        """
        x_local, y_local = self._hex_to_pixel_local(q, r)
        
        # Add centering offsets
        x = x_local + self.offset_x
        y = y_local + self.offset_y
        
        return (x, y)

    def get_corruption_percentage(self) -> float:
        """Calculate global corruption percentage.

        Returns:
            Percentage of corrupted cells (0-100)
        """
        if not self.cells:
            return 0.0

        corrupted = sum(
            1 for cell in self.cells.values()
            if cell.state.value == "corrupted"
        )
        return (corrupted / len(self.cells)) * 100.0

