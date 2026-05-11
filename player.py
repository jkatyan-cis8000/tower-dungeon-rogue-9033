"""Player class handling movement and collision detection."""


class Player:
    """Player class managing player position, health, and movement."""

    def __init__(self, x, y, hp):
        """Initialize player with position and health."""
        self.x = x
        self.y = y
        self.hp = hp
        self.max_hp = 100

    def move(self, dx, dy, game):
        """Move player by dx, dy if the target tile is passable."""
        new_x = self.x + dx
        new_y = self.y + dy

        if self._can_move(new_x, new_y, game):
            self.x = new_x
            self.y = new_y

    def _can_move(self, x, y, game):
        """Check if player can move to position (x, y)."""
        if x < 0 or x >= game.GRID_WIDTH or y < 0 or y >= game.GRID_HEIGHT:
            return False
        if game.grid[y][x] == game.WALL:
            return False
        return True

    def take_damage(self, damage):
        """Reduce player HP by damage amount."""
        self.hp -= damage

    def heal(self, amount):
        """Restore player HP by amount, up to max_hp."""
        self.hp = min(self.hp + amount, self.max_hp)
