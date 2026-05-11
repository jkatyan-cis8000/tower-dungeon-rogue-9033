"""Map generator using BFS to ensure guaranteed path from start to door."""

import random
from main import WALL, FLOOR, DOOR, START, GRID_WIDTH, GRID_HEIGHT


def generate_dungeon(game):
    """Generate a dungeon with guaranteed path from start to door."""
    grid = [[WALL for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
    
    start_pos = (1, 1)
    door_pos = _generate_dungeon_layout(grid, start_pos)
    
    game.grid = grid
    game.door_pos = door_pos
    game.player.x = start_pos[0]
    game.player.y = start_pos[1]


def _generate_dungeon_layout(grid, start_pos):
    """Generate dungeon layout using DFS with guaranteed path."""
    width = len(grid[0])
    height = len(grid)
    
    start_x, start_y = start_pos
    
    grid[start_y][start_x] = START
    
    doors = []
    rooms = _create_rooms(grid, start_pos, doors)
    
    door_pos = _place_door(grid, rooms, doors, start_pos)
    
    _connect_rooms(grid, rooms, start_pos, door_pos)
    
    grid[start_y][start_x] = FLOOR
    grid[door_pos[1]][door_pos[0]] = DOOR
    
    return door_pos


def _create_rooms(grid, start_pos, doors, num_rooms=15):
    """Create random rooms connected to start position."""
    rooms = []
    width = len(grid[0])
    height = len(grid)
    
    def carve_room(x, y, w, h):
        for ry in range(y, min(y + h, height - 1)):
            for rx in range(x, min(x + w, width - 1)):
                if 0 < rx < width - 1 and 0 < ry < height - 1:
                    grid[ry][rx] = FLOOR
        return (x, y, w, h)
    
    def find_valid_spot():
        w = random.randint(3, 7)
        h = random.randint(3, 7)
        x = random.randint(2, width - w - 2)
        y = random.randint(2, height - h - 2)
        return x, y, w, h
    
    def connect_to_existing(room_x, room_y, room_w, room_h, existing_rooms):
        for ex, ey, ew, eh in existing_rooms:
            if (room_x + room_w >= ex and room_x <= ex + ew and
                room_y + room_h >= ey and room_y <= ey + eh):
                return True
            if (room_x <= ex + ew + 1 and room_x + room_w >= ex - 1 and
                room_y <= ey + eh + 1 and room_y + room_h >= ey - 1):
                return True
        return False
    
    rooms.append(carve_room(start_pos[0], start_pos[1], 3, 3))
    
    for _ in range(num_rooms):
        x, y, w, h = find_valid_spot()
        if connect_to_existing(x, y, w, h, rooms):
            room = carve_room(x, y, w, h)
            rooms.append(room)
            
            if random.random() < 0.3:
                doors.append((x + w // 2, y + h // 2))
    
    return rooms


def _place_door(grid, rooms, doors, start_pos):
    """Place door at the farthest reachable location from start."""
    door_candidates = []
    
    for room in rooms:
        x, y, w, h = room
        center_x = x + w // 2
        center_y = y + h // 2
        if (center_x, center_y) != start_pos:
            distance = abs(center_x - start_pos[0]) + abs(center_y - start_pos[1])
            door_candidates.append((distance, center_x, center_y))
    
    if door_candidates:
        door_candidates.sort(reverse=True)
        door_x, door_y = door_candidates[0][1], door_candidates[0][2]
        grid[door_y][door_x] = DOOR
        return (door_x, door_y)
    
    return (start_pos[0] + 2, start_pos[1] + 2)


def _connect_rooms(grid, rooms, start_pos, door_pos):
    """Connect all rooms to ensure path from start to door using BFS."""
    visited = set()
    queue = [(start_pos[0], start_pos[1])]
    visited.add(start_pos)
    
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    
    while queue:
        x, y = queue.pop(0)
        
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            
            if (0 < nx < len(grid[0]) - 1 and 0 < ny < len(grid) - 1 and
                (nx, ny) not in visited and grid[ny][nx] == FLOOR):
                visited.add((nx, ny))
                queue.append((nx, ny))
    
    if door_pos not in visited:
        _ensure_path_to_door(grid, start_pos, door_pos)


def _ensure_path_to_door(grid, start_pos, door_pos):
    """Ensure there's a path from start to door using BFS."""
    width = len(grid[0])
    height = len(grid)
    
    queue = [(start_pos[0], start_pos[1])]
    visited = {start_pos}
    parent = {}
    
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    
    found = False
    while queue and not found:
        x, y = queue.pop(0)
        
        if (x, y) == door_pos:
            found = True
            break
        
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            
            if (0 <= nx < width and 0 <= ny < height and
                (nx, ny) not in visited):
                if grid[ny][nx] == WALL:
                    grid[ny][nx] = FLOOR
                visited.add((nx, ny))
                parent[(nx, ny)] = (x, y)
                queue.append((nx, ny))
    
    if not found:
        grid[door_pos[1]][door_pos[0]] = FLOOR
