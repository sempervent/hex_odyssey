"""Player representation and actions."""

from .config import STABILIZE_AMOUNT, ENERGY_MAX
from .grid import Grid
from .hex_cell import HexCell


class Player:
    """Player character that can move and interact with the grid."""

    def __init__(self, grid: Grid, start_q: int = 0, start_r: int = 0):
        """Initialize player at starting position.

        Args:
            grid: Reference to the game grid
            start_q: Starting q coordinate
            start_r: Starting r coordinate
        """
        self.grid = grid
        self.q = start_q
        self.r = start_r
        self.energy = 100

    def move(self, dq: int, dr: int) -> bool:
        """Move player to adjacent hex.

        Args:
            dq: Change in q coordinate
            dr: Change in r coordinate

        Returns:
            True if move was successful, False otherwise
        """
        new_q = self.q + dq
        new_r = self.r + dr

        if self.grid.get_cell(new_q, new_r) is not None:
            self.q = new_q
            self.r = new_r
            return True
        return False

    def get_current_cell(self) -> HexCell | None:
        """Get the cell the player is currently on.

        Returns:
            HexCell or None if invalid position
        """
        return self.grid.get_cell(self.q, self.r)

    def stabilize(self) -> bool:
        """Stabilize the current hex cell.

        Returns:
            True if stabilization was successful
        """
        cell = self.get_current_cell()
        if cell is None:
            return False

        if self.energy >= 10:
            cell.stabilize(STABILIZE_AMOUNT)
            self.energy = max(0, self.energy - 10)
            return True
        return False
    
    def add_energy(self, amount: int) -> None:
        """Add energy to the player, clamping to maximum.
        
        Args:
            amount: Amount of energy to add
        """
        self.energy = min(ENERGY_MAX, self.energy + amount)

