"""Entry point for Hex Grid Oracle."""

import pygame

from .game import Game


def main() -> None:
    """Main entry point."""
    pygame.init()
    try:
        game = Game()
        game.run()
    finally:
        pygame.quit()


if __name__ == "__main__":
    main()

