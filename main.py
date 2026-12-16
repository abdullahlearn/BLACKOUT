import sys
import pygame

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
RED = (200, 0, 0)

pygame.init()
WIDTH, HEIGHT = 960, 540
FPS = 60
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("BLACKOUT - DAY 7")
clock = pygame.time.Clock()


class Player:
    def __init__(self, x, y):
        self.pos = pygame.Vector2(x, y)
        self.size = 32
        self.speed = 250              # pixels per second
        self.color = (0, 200, 120)

    def update(self, dt):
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

        self.pos += direction * self.speed * dt

        # keep the player inside the screen
        self.pos.x = max(0, min(self.pos.x, WIDTH - self.size))
        self.pos.y = max(0, min(self.pos.y, HEIGHT - self.size))

    def draw(self, surface):
        pygame.draw.rect(surface, self.color, (self.pos.x, self.pos.y, self.size, self.size))


player = Player(400, 300)


def handle_events():
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return False
    return True


def update(dt):
    player.update(dt)


def draw():
    screen.fill((20, 20, 30))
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