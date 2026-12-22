# tilemap.py
import pygame
from settings import TILE_SIZE, FLOOR_COLOR, WALL_COLOR

# '#' = wall, '.' = floor  (40 columns x 26 rows)
LEVEL_1 = [
    "########################################",
    "#..........#..............#............#",
    "#..........#..............#............#",
    "#..........#....##..##....#....####....#",
    "#...............##..##.........####....#",
    "#......................................#",
    "#..........#..............#............#",
    "#..........#..............#............#",
    "####..##########......##########..######",
    "#..........#..............#............#",
    "#..........#..............#............#",
    "#...####...#...########...#....#..#....#",
    "#...#..........#......#........#..#....#",
    "#...#..........#......#........#..#....#",
    "#...####...#...###..###...#....####....#",
    "#..........#..............#............#",
    "#..........#..............#............#",
    "######..########......########..########",
    "#..............#..........#............#",
    "#..............#..........#............#",
    "#....##...##...#...####...#...######...#",
    "#....##...##.......####.......#........#",
    "#..................####.......#........#",
    "#....##...##...#..........#...######...#",
    "#..............#..........#............#",
    "########################################",
]


class TileMap:
    def __init__(self, layout):
        self.layout = layout
        self.floor_rects = []
        self.wall_rects = []
        self.width = len(layout[0]) * TILE_SIZE    # map size in pixels
        self.height = len(layout) * TILE_SIZE
        self.build()

    def build(self):
        """Turn the text layout into rectangles (runs once)."""
        for row_index, row in enumerate(self.layout):
            for col_index, tile in enumerate(row):
                x = col_index * TILE_SIZE
                y = row_index * TILE_SIZE
                rect = pygame.Rect(x, y, TILE_SIZE, TILE_SIZE)
                if tile == "#":
                    self.wall_rects.append(rect)
                else:
                    self.floor_rects.append(rect)
    def draw(self, screen, camera):
        """Draw floor tiles, then wall tiles (runs every frame)."""
        for rect in self.floor_rects:
            pygame.draw.rect(screen, FLOOR_COLOR, camera.apply(rect))
        for rect in self.wall_rects:
            pygame.draw.rect(screen, WALL_COLOR, camera.apply(rect))