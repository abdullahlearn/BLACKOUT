import sys
import pygame
from settings import WIDTH, HEIGHT, FPS, TITLE, BACKGROUND_COLOR
from player import Player

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(TITLE)
clock = pygame.time.Clock()

player = Player(400, 300)


def handle_events():
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return False
    return True


def update(dt):
    player.update(dt)


def draw():
    screen.fill(BACKGROUND_COLOR)
    player.draw(screen)
    pygame.display.flip()


running = True
while running:
    dt = clock.tick(FPS) / 1000
    running = handle_events()
    update(dt)
    draw()

pygame.quit()
sys.exit()