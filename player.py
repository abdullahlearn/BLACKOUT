# player.py  
import pygame
from settings import WIDTH, HEIGHT, PLAYER_SIZE, PLAYER_SPEED, PLAYER_COLOR


class Player:
    def __init__(self, x, y):
        self.pos = pygame.Vector2(x, y)
        self.size = PLAYER_SIZE
        self.speed = PLAYER_SPEED
        self.color = PLAYER_COLOR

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