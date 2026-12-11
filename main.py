import sys
import pygame
pygame.init()
WIDTH, HEIGHT= 960, 540
FPS = 10
print("Hijab Fatima is the best")
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("BLACKOUT - DAY 2")
clock = pygame.time.Clock()

running = True
frame_count = 0
while running:
    # 1. EVENTS
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

    # 2. UPDATE
    frame_count += 1
    fps = int(clock.get_fps())
    pygame.display.set_caption(f"BLACKOUT | FPS: {fps} | Frame: {frame_count}")
    # 3. DRAW
    screen.fill((15, 15, 25))
    pygame.display.flip()

    clock.tick()

pygame.quit()
sys.exit()
