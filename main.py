import sys
import pygame
from settings import WIDTH, HEIGHT, FPS, TITLE, BACKGROUND_COLOR, MAX_DT, PLAYER_START, DRIVE_TILE, EXTRACTION_TILE
from drive import DataDrive
from player import Player
from tilemap import TileMap, LEVEL_1
from camera import Camera
from extraction import ExtractionPoint
from hud import HUD

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(TITLE)
clock = pygame.time.Clock()

player = Player(*PLAYER_START)
tile_map = TileMap(LEVEL_1)
camera = Camera(tile_map.width, tile_map.height)
drive = DataDrive(*DRIVE_TILE)
extraction = ExtractionPoint(*EXTRACTION_TILE)
mission_complete = False
hud = HUD()
hud.show_message("Infiltrate the facility and find the data drive.")

def handle_events():
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            return False
    return True


def update(dt):
    global mission_complete  # we change a variable made outside this function
    if mission_complete:
        return  # mission over: freeze the game

    player.update(dt, tile_map.wall_rects, tile_map.width, tile_map.height)
    camera.follow(player.rect)
    hud.update(dt)

    if drive.try_pickup(player.rect):
        hud.show_message("Data drive acquired! Get to extraction.")

    if extraction.is_reached(player.rect):
        if drive.collected:
            mission_complete = True
        else:
            hud.show_message("You need the data drive first!", 1)


def draw():
    screen.fill(BACKGROUND_COLOR)
    tile_map.draw(screen, camera)
    extraction.draw(screen, camera, drive.collected)  # before the player, so it's underneath
    drive.draw(screen, camera)
    player.draw(screen, camera)
    hud.draw(screen, drive.collected, mission_complete) 
    pygame.display.flip()


running = True
while running:
    dt = min(clock.tick(FPS) / 1000, MAX_DT)
    running = handle_events()
    update(dt)
    draw()

pygame.quit()
sys.exit()