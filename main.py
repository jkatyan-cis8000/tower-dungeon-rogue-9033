"""Main game structure with 80x80 grid, constants, and Game class."""

import sys
import termios
import tty

GRID_WIDTH = 80
GRID_HEIGHT = 80

WALL = 0
FLOOR = 1
DOOR = 2
START = 3


class Game:
    """Main game class handling the game state and loop."""

    def __init__(self):
        """Initialize the game with default state."""
        self.GRID_WIDTH = GRID_WIDTH
        self.GRID_HEIGHT = GRID_HEIGHT
        self.WALL = WALL
        self.FLOOR = FLOOR
        self.DOOR = DOOR
        self.START = START
        self.grid = [[WALL for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
        self.player = None
        self.door_pos = (0, 0)
        self.game_over = False
        self.monsters = []
        self.chests = []

    def initialize(self):
        """Initialize game state including player and level."""
        from player import Player
        self.player = Player(1, 1, 100)
        self.generate_level()
        self.monsters = self.spawn_monsters()
        self.chests = self.spawn_chests()

    def generate_level(self):
        """Generate the initial game level."""
        from map_generator import generate_dungeon
        generate_dungeon(self)

    def render(self):
        """Render the game state to the console."""
        for y in range(GRID_HEIGHT):
            row = ""
            for x in range(GRID_WIDTH):
                # Check player position
                if (x, y) == (self.player.x, self.player.y):
                    row += "P"
                # Check door position
                elif (x, y) == self.door_pos:
                    row += ">"
                # Check monsters
                elif self.grid[y][x] == self.WALL:
                    row += "#"
                elif self.grid[y][x] == self.DOOR:
                    row += ">"
                else:
                    row += "."
            print(row)
        print(f"HP: {self.player.hp}/{self.player.max_hp}")
        print(f"Monsters: {len([m for m in self.monsters if m.alive])}")
        print("Controls: W/A/S/D to move, Q to quit")

    def update(self):
        """Update game state based on player input."""
        from ui import render_victory, render_game_over
        
        if self.game_over:
            return
            
        key = self._get_key()
        
        if key == 'q' or key == 'Q':
            self.game_over = True
            return
            
        # Calculate new position
        dx, dy = 0, 0
        if key == 'w' or key == 'W':
            dx, dy = 0, -1
        elif key == 's' or key == 'S':
            dx, dy = 0, 1
        elif key == 'a' or key == 'A':
            dx, dy = -1, 0
        elif key == 'd' or key == 'D':
            dx, dy = 1, 0
        else:
            return  # Invalid key
            
        new_x = self.player.x + dx
        new_y = self.player.y + dy
        
        # Check for wall collision
        if new_x < 0 or new_x >= GRID_WIDTH or new_y < 0 or new_y >= GRID_HEIGHT:
            return
        if self.grid[new_y][new_x] == self.WALL:
            return
            
        # Check for monster combat
        for monster in self.monsters:
            if monster.alive and monster.x == new_x and monster.y == new_y:
                self.combat(monster)
                return
                
        # Move player
        self.player.x = new_x
        self.player.y = new_y
        
        # Check for chest interaction
        for chest in self.chests:
            if not chest.opened and chest.x == new_x and chest.y == new_y:
                chest.interact(self.player)
                
        # Check for door (victory condition)
        if (self.player.x, self.player.y) == self.door_pos:
            self.game_over = True
            render_victory()
            
        # Check for player death
        if self.player.hp <= 0:
            self.game_over = True
            render_game_over()

    def _get_key(self):
        """Get single keypress without enter."""
        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        try:
            tty.setcbreak(fd)
            ch = sys.stdin.read(1)
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
        return ch

    def spawn_monsters(self):
        """Spawn monsters on floor tiles."""
        from monsters import spawn_monsters
        return spawn_monsters(self, count=5)

    def spawn_chests(self):
        """Spawn treasure chests on floor tiles."""
        import random
        from chest import Chest
        chests = []
        floor_positions = []
        for y in range(GRID_HEIGHT):
            for x in range(GRID_WIDTH):
                if self.grid[y][x] == self.FLOOR and not (x == 1 and y == 1):
                    floor_positions.append((x, y))
        
        # Spawn 3 chests at random floor positions
        for _ in range(3):
            if floor_positions:
                idx = random.randint(0, len(floor_positions) - 1)
                x, y = floor_positions.pop(idx)
                chest = Chest(x, y)
                chests.append(chest)
        
        return chests

    def combat(self, monster):
        """Handle combat between player and monster."""
        # Player attacks monster
        monster.take_damage(10)  # Player attack damage
        
        # Monster counter-attacks if still alive
        if monster.alive:
            self.player.take_damage(monster.attack)

    def run(self):
        """Run the main game loop."""
        self.initialize()
        while not self.game_over:
            self.render()
            self.update()
