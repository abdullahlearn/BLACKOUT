# extraction.py
import pygame
from settings import TILE_SIZE, EXTRACTION_LOCKED_COLOR, EXTRACTION_OPEN_COLOR


class ExtractionPoint:
    def __init__(self, col, row):
        # fills exactly one tile
        self.rect = pygame.Rect(col * TILE_SIZE, row * TILE_SIZE,
                                TILE_SIZE, TILE_SIZE)

    def is_reached(self, player_rect):
        return player_rect.colliderect(self.rect)

    def draw(self, surface, camera, unlocked):
        if unlocked:
            pygame.draw.rect(surface, EXTRACTION_OPEN_COLOR, camera.apply(self.rect))
        else:
            # the 3 means draw only an outline, 3 pixels thick
            pygame.draw.rect(surface, EXTRACTION_LOCKED_COLOR, camera.apply(self.rect), 3)