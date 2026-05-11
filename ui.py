"""UI module for displaying player stats, monster stats, and level info."""

from main import GRID_WIDTH, GRID_HEIGHT


def render_stats(player):
    """Render player stats to the console."""
    print(f"HP: {player.hp}/{player.max_hp}")


def render_ui(game):
    """Render complete UI including game stats and information."""
    print(f"HP: {game.player.hp}/{game.player.max_hp}")
    print(f"Position: ({game.player.x}, {game.player.y})")
    print(f"Door: {game.door_pos}")


def render_game_over():
    """Render game over screen."""
    print("\n" + "=" * 40)
    print("         GAME OVER")
    print("=" * 40)


def render_victory():
    """Render victory screen."""
    print("\n" + "=" * 40)
    print("       VICTORY!")
    print("=" * 40)
