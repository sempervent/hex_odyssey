"""Main game loop and state management."""

import pygame
import math

from .config import (
    SCREEN_WIDTH,
    SCREEN_HEIGHT,
    FPS,
    HEX_RADIUS,
    TICK_RATE,
    COLOR_BACKGROUND,
    COLOR_PLAYER,
    GRID_COLS,
    GRID_ROWS,
)
from .grid import Grid
from .player import Player
from .states import GameState
from .ui import draw_hud, draw_text


class Game:
    """Main game class managing the game loop."""

    def __init__(self, width: int = SCREEN_WIDTH, height: int = SCREEN_HEIGHT):
        """Initialize the game.

        Args:
            width: Window width
            height: Window height
        """
        self.width = width
        self.height = height
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("Hex Grid Oracle")
        self.clock = pygame.time.Clock()
        self.running = True
        self.tick_count = 0
        self.state = GameState.PLAYING

        # Game objects
        self.grid = Grid()
        self.player = Player(self.grid, start_q=GRID_COLS // 2, start_r=GRID_ROWS // 2)

        # Font
        self.font = pygame.font.Font(None, 24)
        
        # Debug flag for showing grid bounds
        self.debug_grid_bounds = False

    def handle_events(self) -> None:
        """Handle pygame events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.running = False
                elif event.key == pygame.K_F1:
                    # Toggle debug grid bounds
                    self.debug_grid_bounds = not self.debug_grid_bounds
                elif event.key == pygame.K_SPACE:
                    self.player.stabilize()
                elif self.state == GameState.PLAYING:
                    # Movement
                    if event.key in (pygame.K_UP, pygame.K_w):
                        self.player.move(0, -1)
                    elif event.key in (pygame.K_DOWN, pygame.K_s):
                        self.player.move(0, 1)
                    elif event.key in (pygame.K_LEFT, pygame.K_a):
                        self.player.move(-1, 0)
                    elif event.key in (pygame.K_RIGHT, pygame.K_d):
                        self.player.move(1, 0)
                    # Diagonal movement (hex neighbors)
                    elif event.key == pygame.K_q:
                        self.player.move(-1, 1)
                    elif event.key == pygame.K_e:
                        self.player.move(1, -1)

    def update(self) -> None:
        """Update game state."""
        if self.state != GameState.PLAYING:
            return

        self.tick_count += 1

        # Update grid at specified tick rate
        if self.tick_count % TICK_RATE == 0:
            self.grid.update()
        
        # Update pickups (spawning) - check every frame
        self.grid.update_pickups()
        
        # Handle pickup collection
        self.handle_pickup_collection()
    
    def handle_pickup_collection(self) -> None:
        """Check if player is standing on a pickup and collect it."""
        player_q, player_r = self.player.q, self.player.r
        collected: list[EnergyPickup] = []
        
        for pickup in self.grid.pickups:
            if pickup.q == player_q and pickup.r == player_r:
                self.player.add_energy(pickup.value)
                collected.append(pickup)
        
        # Remove collected pickups from grid
        if collected:
            for p in collected:
                self.grid.pickups.remove(p)

    def draw_hex(self, q: int, r: int, color: tuple[int, int, int]) -> None:
        """Draw a hexagon at the given coordinates.

        Args:
            q: Hex coordinate q
            r: Hex coordinate r
            color: RGB color tuple
        """
        x, y = self.grid.hex_to_pixel(q, r)

        # Pointy-topped hexagon vertices
        points = []
        for i in range(6):
            angle = math.pi / 3 * i - math.pi / 6  # Offset for pointy-top
            px = x + HEX_RADIUS * math.cos(angle)
            py = y + HEX_RADIUS * math.sin(angle)
            points.append((px, py))

        pygame.draw.polygon(self.screen, color, points)
        pygame.draw.polygon(self.screen, (0, 0, 0), points, 2)
    
    def draw_debug_grid_bounds(self) -> None:
        """Draw a debug rectangle around the grid bounds."""
        rect = pygame.Rect(
            int(self.grid.offset_x),
            int(self.grid.offset_y),
            int(self.grid.grid_pixel_width),
            int(self.grid.grid_pixel_height),
        )
        pygame.draw.rect(self.screen, (80, 80, 80), rect, width=1)
    
    def draw_pickups(self) -> None:
        """Draw energy pickups on the grid."""
        for pickup in self.grid.pickups:
            x, y = self.grid.hex_to_pixel(pickup.q, pickup.r)
            
            # Different colors and sizes based on value
            if pickup.value == 1:
                color = (180, 180, 255)  # Small, pale blue
                radius = 4
            elif pickup.value == 10:
                color = (255, 215, 0)  # Gold
                radius = 6
            else:  # 100
                color = (255, 80, 80)  # Red, high-value
                radius = 8
            
            pygame.draw.circle(self.screen, color, (int(x), int(y)), radius)
            # Add a subtle outline
            pygame.draw.circle(self.screen, (255, 255, 255), (int(x), int(y)), radius, width=1)

    def draw(self) -> None:
        """Draw the current frame."""
        self.screen.fill(COLOR_BACKGROUND)
        
        # Draw debug grid bounds if enabled
        if self.debug_grid_bounds:
            self.draw_debug_grid_bounds()

        # Draw grid
        for cell in self.grid.iter_cells():
            color = cell.to_color()
            self.draw_hex(cell.q, cell.r, color)
        
        # Draw pickups
        self.draw_pickups()

        # Draw player
        px, py = self.grid.hex_to_pixel(self.player.q, self.player.r)
        pygame.draw.circle(self.screen, COLOR_PLAYER, (int(px), int(py)), 8)

        # Draw HUD
        corruption = self.grid.get_corruption_percentage()
        draw_hud(self.screen, corruption, self.tick_count, self.player.energy, self.font)

        # Draw instructions
        draw_text(
            self.screen,
            "WASD/Arrows: Move | SPACE: Stabilize | ESC: Quit",
            self.width - 400,
            self.height - 30,
            self.font,
        )

        pygame.display.flip()

    def run(self) -> None:
        """Run the main game loop."""
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)

