"""Game state management."""

from enum import Enum


class GameState(Enum):
    """Game state enumeration."""

    MENU = "menu"
    PLAYING = "playing"
    PAUSED = "paused"
    GAME_OVER = "game_over"

