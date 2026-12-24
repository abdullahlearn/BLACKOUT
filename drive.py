# drive.py
import pygame
from settings import TILE_SIZE, DRIVE_SIZE, DRIVE_COLOR


class DataDrive:
    def __init__(self, col, row):
        self.rect = pygame.Rect(0, 0, DRIVE_SIZE, DRIVE_SIZE)
        # center the drive inside its tile
        self.rect.center = (col * TILE_SIZE + TILE_SIZE // 2,
                            row * TILE_SIZE + TILE_SIZE // 2)
        self.collected = False

    def try_pickup(self, player_rect):
        """Return True only on the frame the drive is picked up."""
        if not self.collected and player_rect.colliderect(self.rect):
            self.collected = True
            return True
        return False

    def draw(self, surface, camera):
        if not self.collected:
            pygame.draw.rect(surface, DRIVE_COLOR, camera.apply(self.rect))