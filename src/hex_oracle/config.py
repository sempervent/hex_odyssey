"""Configuration constants for Hex Grid Oracle."""

# Screen settings
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
FPS = 60

# Grid settings
GRID_COLS = 15
GRID_ROWS = 10
HEX_RADIUS = 24.0

# Pointy-topped hex geometry
HEX_WIDTH = HEX_RADIUS * 2.0
HEX_HEIGHT = (3 ** 0.5) * HEX_RADIUS  # sqrt(3) * R
# For pointy-topped hexes: horizontal spacing = sqrt(3) * R, vertical = 3/2 * R
HEX_HORIZ_SPACING = HEX_HEIGHT  # sqrt(3) * R
HEX_VERT_SPACING = 1.5 * HEX_RADIUS  # 3/2 * R

# Colors
COLOR_BACKGROUND = (10, 10, 15)
COLOR_NORMAL = (100, 150, 200)
COLOR_RISK = (200, 150, 50)
COLOR_CORRUPTED = (150, 50, 50)
COLOR_PLAYER = (255, 255, 255)
COLOR_TEXT = (220, 220, 220)

# Game mechanics
TICK_RATE = 30  # Update grid every N frames
CORRUPTION_SPREAD_CHANCE = 0.05  # Chance per tick for corruption to spread to neighbor
NORMAL_TO_RISK_CHANCE = 0.01  # Chance per tick for normal -> risk
RISK_TO_CORRUPTED_CHANCE = 0.02  # Chance per tick for risk -> corrupted
STABILIZE_AMOUNT = 20  # Amount to reduce corruption value when stabilizing

# Energy system
ENERGY_MAX = 999  # Maximum energy cap

# Pickup system
ENERGY_PICKUP_VALUES = (1, 10, 100)  # Possible pickup values
PICKUP_MAX_ACTIVE = 8  # Maximum pickups on the grid at once
PICKUP_SPAWN_INTERVAL_TICKS = 60  # Try to spawn every N ticks (every 1-2 seconds at 60 FPS)
PICKUP_SPAWN_CHANCE = 0.7  # Probability (0.0-1.0) when interval hits

