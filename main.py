import sys
import pygame
from settings import WIDTH, HEIGHT, FPS, TITLE, BACKGROUND_COLOR, MAX_DT, PLAYER_START, DRIVE_TILE
from drive import DataDrive
from player import Player
from tilemap import TileMap, LEVEL_1
from camera import Camera

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(TITLE)
clock = pygame.time.Clock()

player = Player(*PLAYER_START)
tile_map = TileMap(LEVEL_1)
camera = Camera(tile_map.width, tile_map.height)
drive = DataDrive(*DRIVE_TILE)

def handle_events():
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            return False
    return True


def update(dt):
    player.update(dt, tile_map.wall_rects, tile_map.width, tile_map.height)
    camera.follow(player.rect)
    if drive.try_pickup(player.rect):
        pygame.display.set_caption(TITLE + " - DRIVE ACQUIRED")

def draw():
    screen.fill(BACKGROUND_COLOR)
    tile_map.draw(screen, camera)
    drive.draw(screen, camera)
    player.draw(screen, camera)
    pygame.display.flip()


running = True
while running:
    dt = min(clock.tick(FPS) / 1000, MAX_DT)
    running = handle_events()
    update(dt)
    draw()

pygame.quit()
sys.exit()