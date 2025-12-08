"""Hex cell representation with state and corruption mechanics."""

from enum import Enum
import random

from .config import (
    COLOR_NORMAL,
    COLOR_RISK,
    COLOR_CORRUPTED,
    NORMAL_TO_RISK_CHANCE,
    RISK_TO_CORRUPTED_CHANCE,
    CORRUPTION_SPREAD_CHANCE,
)


class CellState(Enum):
    """Cell state enumeration."""

    NORMAL = "normal"
    RISK = "risk"
    CORRUPTED = "corrupted"


class HexCell:
    """Represents a single hex cell in the grid."""

    def __init__(self, q: int, r: int, value: int = 50):
        """Initialize a hex cell.

        Args:
            q: Axial coordinate q
            r: Axial coordinate r
            value: Initial value (0-100)
        """
        self.q = q
        self.r = r
        self.value = max(0, min(100, value))
        self._update_state_from_value()

    def _update_state_from_value(self) -> None:
        """Update state based on current value."""
        if self.value < 30:
            self.state = CellState.CORRUPTED
        elif self.value < 60:
            self.state = CellState.RISK
        else:
            self.state = CellState.NORMAL

    def update(self, neighbors: list["HexCell"]) -> None:
        """Update cell state based on corruption mechanics.

        Args:
            neighbors: List of neighboring hex cells
        """
        # Random chance to degrade
        if self.state == CellState.NORMAL:
            if random.random() < NORMAL_TO_RISK_CHANCE:
                self.value = max(0, self.value - 10)
        elif self.state == CellState.RISK:
            if random.random() < RISK_TO_CORRUPTED_CHANCE:
                self.value = max(0, self.value - 15)

        # Spread from corrupted neighbors
        corrupted_neighbors = [n for n in neighbors if n.state == CellState.CORRUPTED]
        if corrupted_neighbors and random.random() < CORRUPTION_SPREAD_CHANCE:
            self.value = max(0, self.value - 5)

        # Gradual decay
        if self.state != CellState.NORMAL:
            self.value = max(0, self.value - 0.1)

        self._update_state_from_value()

    def stabilize(self, amount: int) -> None:
        """Reduce corruption by stabilizing the cell.

        Args:
            amount: Amount to increase value by
        """
        self.value = min(100, self.value + amount)
        self._update_state_from_value()

    def to_color(self) -> tuple[int, int, int]:
        """Get color for rendering based on state.

        Returns:
            RGB color tuple
        """
        if self.state == CellState.CORRUPTED:
            return COLOR_CORRUPTED
        elif self.state == CellState.RISK:
            return COLOR_RISK
        else:
            return COLOR_NORMAL

