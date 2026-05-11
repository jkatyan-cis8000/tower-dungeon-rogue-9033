"""Monster system for combat gameplay."""

import random
from main import GRID_WIDTH, GRID_HEIGHT, FLOOR


class Monster:
    """Monster class managing enemy HP, attack, and placement."""

    def __init__(self, x, y, hp, attack):
        """Initialize monster with position, HP, and attack stats."""
        self.x = x
        self.y = y
        self.hp = hp
        self.attack = attack
        self.alive = True

    def take_damage(self, damage):
        """Reduce monster HP by damage amount."""
        self.hp -= damage
        if self.hp <= 0:
            self.alive = False

    def get_pos(self):
        """Return monster position as tuple."""
        return (self.x, self.y)


def spawn_monsters(game, count=5):
    """Spawn random monsters on floor tiles."""
    monsters = []
    for _ in range(count):
        x = random.randint(1, GRID_WIDTH - 2)
        y = random.randint(1, GRID_HEIGHT - 2)
        
        while game.grid[y][x] != FLOOR or (x == game.player.x and y == game.player.y):
            x = random.randint(1, GRID_WIDTH - 2)
            y = random.randint(1, GRID_HEIGHT - 2)
        
        hp = random.randint(20, 40)
        attack = random.randint(5, 10)
        monster = Monster(x, y, hp, attack)
        monsters.append(monster)
    
    return monsters
