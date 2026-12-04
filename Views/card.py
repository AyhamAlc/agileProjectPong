#this is for reusable pop up card component when clicking pause or scoreboard, it will be used in the game over screen as well.

import pygame
from Shared.settings import COLORS, WIDTH, HEIGHT

class ModalCard:
    def __init__(self, screen, width=560, height=560, overlay=215):
        self.width = width
        self.height = height
        self.card_rect = pygame.Rect((WIDTH - width) // 2, (HEIGHT - height) // 2, width, height)
        self.overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        self.overlay.fill((11, 16, 32, overlay)) # RGBA color with alpha for transparency
    def draw(self,surface):
        surface.blit(self.overlay, (0, 0))
        pygame.draw.rect(surface, COLORS["card_bg"], self.card_rect, border_radius=16)
        pygame.draw.rect(surface, COLORS["card_border"], self.card_rect, width=2, border_radius=16)
