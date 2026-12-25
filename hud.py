# hud.py
import pygame
from settings import (WIDTH, HEIGHT, HUD_FONT_SIZE, HUD_BIG_FONT_SIZE,
                      HUD_TEXT_COLOR, HUD_PANEL_COLOR, HUD_ALERT_COLOR,
                      HUD_SUCCESS_COLOR, MESSAGE_SECONDS)


class HUD:
    def __init__(self):
        # None means "use Pygame's built-in font"; create fonts once, not every frame
        self.font = pygame.font.Font(None, HUD_FONT_SIZE)
        self.big_font = pygame.font.Font(None, HUD_BIG_FONT_SIZE)
        self.message = ""
        self.message_time = 0  # seconds left to show the message

    def show_message(self, text, seconds=MESSAGE_SECONDS):
        self.message = text
        self.message_time = seconds

    def update(self, dt):
        if self.message_time > 0:
            self.message_time -= dt

    def draw_text(self, surface, text, font, color, center):
        """Draw text with a dark panel behind it, centred on a screen point."""
        image = font.render(text, True, color)  # text becomes a picture
        rect = image.get_rect(center=center)
        pygame.draw.rect(surface, HUD_PANEL_COLOR, rect.inflate(20, 12))
        surface.blit(image, rect)  # paste the picture onto the screen

    def draw(self, surface, has_drive, mission_complete):
        if mission_complete:
            self.draw_text(surface, "MISSION COMPLETE", self.big_font,
                           HUD_SUCCESS_COLOR, (WIDTH // 2, HEIGHT // 2 - 20))
            self.draw_text(surface, "Press ESC to quit", self.font,
                           HUD_TEXT_COLOR, (WIDTH // 2, HEIGHT // 2 + 35))
            return  # nothing else needed on the end screen

        if has_drive:
            objective = "OBJECTIVE: Reach the extraction point"
        else:
            objective = "OBJECTIVE: Steal the data drive"
        self.draw_text(surface, objective, self.font, HUD_TEXT_COLOR,
                       (WIDTH // 2, 24))

        if self.message_time > 0:
            self.draw_text(surface, self.message, self.font, HUD_ALERT_COLOR,
                           (WIDTH // 2, HEIGHT - 40))