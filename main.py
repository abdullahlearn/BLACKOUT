import sys
import pygame
from settings import WIDTH, HEIGHT, FPS, TITLE, BACKGROUND_COLOR, MAX_DT
from player import Player
from tilemap import TileMap, LEVEL_1

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(TITLE)
clock = pygame.time.Clock()

player = Player(400, 300)
tile_map = TileMap(LEVEL_1)


def handle_events():
    for event in pygame.event.get():
       if event.type == pygame.QUIT:
            return False
       if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            return False
    return True


def update(dt):
    player.update(dt, tile_map.wall_rects)


def draw():
    screen.fill(BACKGROUND_COLOR)
    tile_map.draw(screen)
    player.draw(screen)
    pygame.display.flip()


running = True
while running:
    dt = min(clock.tick(FPS) / 1000, MAX_DT)   # <-- CHANGED
    running = handle_events()
    update(dt)
    draw()

pygame.quit()
sys.exit()