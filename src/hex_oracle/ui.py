"""UI rendering helpers."""

import pygame

from .config import COLOR_TEXT, COLOR_BACKGROUND


def draw_text(
    surface: pygame.Surface,
    text: str,
    x: int,
    y: int,
    font: pygame.font.Font,
    color: tuple[int, int, int] = COLOR_TEXT,
) -> None:
    """Draw text on a surface.

    Args:
        surface: Pygame surface to draw on
        text: Text to draw
        x: X coordinate
        y: Y coordinate
        font: Pygame font object
        color: Text color (RGB tuple)
    """
    text_surface = font.render(text, True, color)
    surface.blit(text_surface, (x, y))


def draw_hud(
    surface: pygame.Surface,
    corruption_percent: float,
    tick_count: int,
    player_energy: int,
    font: pygame.font.Font,
) -> None:
    """Draw the HUD overlay.

    Args:
        surface: Pygame surface to draw on
        corruption_percent: Global corruption percentage
        tick_count: Current tick/frame count
        player_energy: Player energy level
        font: Pygame font object
    """
    # Semi-transparent background for HUD
    hud_rect = pygame.Rect(10, 10, 300, 100)
    hud_surface = pygame.Surface((hud_rect.width, hud_rect.height))
    hud_surface.set_alpha(180)
    hud_surface.fill(COLOR_BACKGROUND)
    surface.blit(hud_surface, hud_rect.topleft)

    # Draw HUD text
    draw_text(surface, f"Corruption: {corruption_percent:.1f}%", 20, 20, font)
    draw_text(surface, f"Tick: {tick_count}", 20, 50, font)
    draw_text(surface, f"Energy: {player_energy}", 20, 80, font)

