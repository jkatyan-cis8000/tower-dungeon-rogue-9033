"""Treasure chest that restores 20-30 HP when touched."""

import random


class Chest:
    """Treasure chest class that restores player HP on interaction."""

    def __init__(self, x, y):
        """Initialize chest at position with randomized HP restoration."""
        self.x = x
        self.y = y
        self.hp_restored = random.randint(20, 30)
        self.opened = False

    def interact(self, player):
        """Interact with chest to restore player HP."""
        if not self.opened:
            player.heal(self.hp_restored)
            self.opened = True
            return True
        return False

    def get_restored_hp(self):
        """Get the amount of HP this chest restores."""
        return self.hp_restored
