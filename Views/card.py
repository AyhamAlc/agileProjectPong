#this is for reusable pop up card component when clicking pause or scoreboard, it will be used in the game over screen as well.

import pygame


from Shared.settings import COLORS, WIDTH, HEIGHT, CENTER_ALIGNMENT, HORIZONTAL_ALIGNMENT, VERTICAL_ALIGNMENT
from Shared.translations import t, get_font

from Models.textrect import TextRect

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

class NotificationCard:
    def __init__(self, screen, width=420, height=90, duration=2500, fade_duration=500):
        self.screen = screen
        self.width = width
        self.height = height

        self.card_rect = pygame.Rect((WIDTH - width) // 2, (HEIGHT - height) // 2 - 100, width, height) # moves the card slightly above center
        # fading card doesn't interrupt gameplay
        self.duration = duration
        self.fade_duration = fade_duration
        self.start_time = None
        self.active = False
        self.message = ""

    def show(self, message):
        self.message = message
        self.start_time = pygame.time.get_ticks()
        self.active = True

    def hide(self):
        self.active = False

    def draw(self):
        if not self.active:
            return

        elapsed = pygame.time.get_ticks() - self.start_time

        if elapsed >= self.duration + self.fade_duration:
            self.active = False
            return

        if elapsed < self.fade_duration:
            alpha = int(255 * elapsed / self.fade_duration)
        elif elapsed > self.duration:
            remaining = self.duration + self.fade_duration - elapsed
            alpha = int(255 * remaining / self.fade_duration)
        else:
            alpha = 255

        card_surface = pygame.Surface((self.width, self.height), pygame.SRCALPHA)

        bg = (*COLORS["card_bg"][:3], int(alpha * 0.65))
        border = (*COLORS["card_border"][:3], alpha)

        pygame.draw.rect(card_surface, bg, card_surface.get_rect(), border_radius=16)
        pygame.draw.rect(card_surface, border, card_surface.get_rect(), width=2, border_radius=16)

        # Create a separate surface for the text
        text_surface = pygame.Surface((self.width, self.height), pygame.SRCALPHA)

        text_rect = TextRect(
            left=0,
            top=0,
            width=self.width,
            height=self.height,
            text=self.message,
            text_color=COLORS["mint"],
            bg_color=pygame.Color(0, 0, 0, 0),
            font=get_font(30, bold=True),
            vertical_alignment=VERTICAL_ALIGNMENT[CENTER_ALIGNMENT],
            horizontal_alignment=HORIZONTAL_ALIGNMENT[CENTER_ALIGNMENT])

        text_rect.draw(text_surface)

        # Apply the text fade animation
        text_surface.set_alpha(alpha)
        card_surface.blit(text_surface, (0, 0))

        self.screen.blit(card_surface, self.card_rect) # Draw the completed card


class QuestionCard:
    def __init__(self, screen, width=700, height=300):
        self.screen = screen
        self.modal_card = ModalCard(screen, width, height)
        self.active = False
        self.question = ""

    def show(self, question):
        self.question = question
        self.active = True

    def hide(self):
        self.active = False

    def draw(self):
        if not self.active:
            return
        
        self.modal_card.draw(self.screen)
        center_x = self.modal_card.card_rect.centerx
        card_top = self.modal_card.card_rect.top

        # Card heading
        title = get_font(36, bold=True).render(t("icebreaker_ques"), True, COLORS["mint"])
        self.screen.blit(title, title.get_rect(center=(center_x, card_top + 45)))

        # Question text
        question = get_font(30).render(self.question, True, COLORS["text_light"])
        self.screen.blit(question, question.get_rect(center=(center_x, card_top + 150)))

        # Keyboard instructions
        controls = get_font(24).render(t("question_controls"), True, COLORS["text_muted"])
        self.screen.blit(controls, controls.get_rect(center=(center_x, card_top + 255)))

