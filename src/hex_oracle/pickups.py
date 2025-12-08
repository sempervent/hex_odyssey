"""Energy pickup system."""

from dataclasses import dataclass


@dataclass
class EnergyPickup:
    """Represents an energy pickup on the grid."""

    q: int
    r: int
    value: int  # 1, 10, or 100

    def get_tier(self) -> str:
        """Get the tier name for this pickup.

        Returns:
            "small", "medium", or "large"
        """
        if self.value == 1:
            return "small"
        elif self.value == 10:
            return "medium"
        else:  # 100
            return "large"

