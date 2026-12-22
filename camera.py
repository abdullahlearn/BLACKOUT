# camera.py
import pygame
from settings import WIDTH, HEIGHT


class Camera:
    def __init__(self, map_width, map_height):
        self.map_width = map_width
        self.map_height = map_height
        self.offset = pygame.Vector2(0, 0)  # top-left corner of the view, in map pixels

    def follow(self, target_rect):
        """Centre the view on the target, without showing past the map edges."""
        x = target_rect.centerx - WIDTH // 2
        y = target_rect.centery - HEIGHT // 2
        self.offset.x = max(0, min(x, self.map_width - WIDTH))
        self.offset.y = max(0, min(y, self.map_height - HEIGHT))

    def apply(self, rect):
        """Return a copy of a map rect, moved to where it belongs on screen."""
        return rect.move(-self.offset.x, -self.offset.y)