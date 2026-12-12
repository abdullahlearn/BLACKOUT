import sys
import pygame
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
RED = (200, 0, 0)

pygame.init()
WIDTH, HEIGHT= 960, 540
FPS = 60
print("Hijab Fatima is the best")
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("BLACKOUT - DAY 4")
clock = pygame.time.Clock()

running = True
frame_count = 0
player_x = 400
player_y = 300
player_size = 32
player_speed = 5   # pixels moved per frame
while running:
    # 1. EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

       # 2. UPDATE
    keys = pygame.key.get_pressed()

    if keys[pygame.K_a] or keys[pygame.K_LEFT]:
        player_x -= player_speed
    if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
        player_x += player_speed
    if keys[pygame.K_w] or keys[pygame.K_UP]:
        player_y -= player_speed
    if keys[pygame.K_s] or keys[pygame.K_DOWN]:
        player_y += player_speed

    if player_x < 0:
        player_x = 0
    if player_x > WIDTH - player_size:
        player_x = WIDTH - player_size
    if player_y < 0:
        player_y = 0
    if player_y > HEIGHT - player_size:
        player_y = HEIGHT - player_size

    frame_count += 1
    fps = int(clock.get_fps())
    pygame.display.set_caption(f"BLACKOUT | FPS: {fps} | Frame: {frame_count}")
    # 3. DRAW
    screen.fill((15, 15, 25))
    pygame.draw.rect(screen, WHITE, (player_x, player_y, player_size, player_size))
    pygame.display.flip()

    clock.tick(FPS)

pygame.quit()
sys.exit()
