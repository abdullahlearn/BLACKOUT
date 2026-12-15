import sys
import pygame
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
RED = (200, 0, 0)

pygame.init()
WIDTH, HEIGHT= 960, 540
FPS = 60
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("BLACKOUT - DAY 6")
clock = pygame.time.Clock()

running = True
frame_count = 0
player_x = 400
player_y = 300
player_size = 32
player_speed = 5   # pixels moved per frame
player_pos = pygame.Vector2(400, 300)   # use your old starting x, y
player_speed = 250                      # pixels per second, tune it
def handle_events():
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return False
    return True


def update(dt, player_pos):
    direction = pygame.Vector2(0, 0)
    keys = pygame.key.get_pressed()
    if keys[pygame.K_a] or keys[pygame.K_LEFT]:
        direction.x -= 1
    if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
        direction.x += 1
    if keys[pygame.K_w] or keys[pygame.K_UP]:
        direction.y -= 1
    if keys[pygame.K_s] or keys[pygame.K_DOWN]:
        direction.y += 1

    if direction.length() > 0:
        direction = direction.normalize()

    player_pos.x += direction.x * player_speed * dt
    player_pos.y += direction.y * player_speed * dt

    player_pos.x = max(0, min(player_pos.x, screen.get_width() - player_size))
    player_pos.y = max(0, min(player_pos.y, screen.get_height() - player_size))


def draw(player_pos):
    screen.fill((20, 20, 30))
    pygame.draw.rect(screen, (0, 200, 120), (player_pos.x, player_pos.y, player_size, player_size))
    pygame.display.flip()
while running:
    dt = clock.tick(60) / 1000
    running = handle_events()
    update(dt, player_pos)
    draw(player_pos)

pygame.quit()
sys.exit()
