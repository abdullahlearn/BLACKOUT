# player.py
import pygame
from settings import PLAYER_SIZE, PLAYER_SPEED, PLAYER_COLOR


class Player:
    def __init__(self, x, y):
        self.pos = pygame.Vector2(x, y)  # exact (float) position
        self.size = PLAYER_SIZE
        self.speed = PLAYER_SPEED
        self.color = PLAYER_COLOR
        # the rect is what we use for collision and drawing
        self.rect = pygame.Rect(x, y, self.size, self.size)

    def update(self, dt, walls, map_width, map_height):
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

        velocity = direction * self.speed * dt

        # --- move on the X axis only, then fix collisions ---
        self.pos.x += velocity.x
        self.rect.x = round(self.pos.x)
        for wall in walls:
            if self.rect.colliderect(wall):
                if velocity.x > 0:      # moving right: stop at wall's left side
                    self.rect.right = wall.left
                elif velocity.x < 0:    # moving left: stop at wall's right side
                    self.rect.left = wall.right
                self.pos.x = self.rect.x

        # --- move on the Y axis only, then fix collisions ---
        self.pos.y += velocity.y
        self.rect.y = round(self.pos.y)
        for wall in walls:
            if self.rect.colliderect(wall):
                if velocity.y > 0:      # moving down: stop at wall's top side
                    self.rect.bottom = wall.top
                elif velocity.y < 0:    # moving up: stop at wall's bottom side
                    self.rect.top = wall.bottom
                self.pos.y = self.rect.y

        # safety net: keep the player inside the map
        self.pos.x = max(0, min(self.pos.x, map_width - self.size))
        self.pos.y = max(0, min(self.pos.y, map_height - self.size))
        self.rect.topleft = (round(self.pos.x), round(self.pos.y))

    def draw(self, surface, camera):
        pygame.draw.rect(surface, self.color, camera.apply(self.rect))