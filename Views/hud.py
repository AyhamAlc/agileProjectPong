#This includes interactive components for the HUD (Heads-Up Display) in the game. It handles the display of player stats, inventory, and other relevant information during gameplay.
#Now it has pause and quit buttons. 

import pygame
from Shared.settings import COLORS
from Shared.translations import t, get_font

from Views.card import ModalCard, NotificationCard, QuestionCard

from Models.textrect import TextRect
from Shared.sfx import sfx
from Shared.settings import CENTER_ALIGNMENT as CENTER
from Shared.settings import HORIZONTAL_ALIGNMENT as HORIZONTAL
from Shared.settings import VERTICAL_ALIGNMENT as VERTICAL

class HUD:
    #The HUD includes pause, quit and pause reminder after pressing pause. It also prompts the user to press spacebar to serve. 
    def __init__(self, screen):
        self.screen = screen

        # Fonts
        self.font = pygame.font.SysFont(None, 28, bold=True)
        self.font_sub = pygame.font.SysFont(None, 32)

        # Pause button
        symbol = "||"

        self.pause_rect = TextRect(
            1140, 20, 50, 40,
            symbol,
            pygame.Color(COLORS["mint"]),
            pygame.Color(COLORS["btc_sec"]),
            self.font,
            VERTICAL[CENTER],
            HORIZONTAL[CENTER]
        )

        # Exit button
        self.exit_rect = TextRect(
            1205, 20, 50, 40,
            "X",
            pygame.Color((220, 80, 80)),
            pygame.Color(COLORS["btc_sec"]),
            self.font,
            VERTICAL[CENTER],
            HORIZONTAL[CENTER]
        )
        #pop up card 

         

        self.modal_card = ModalCard(screen, width=420, height=200, overlay=215)
        self.notification = NotificationCard(screen)

        self.question_card = QuestionCard(screen)

    #handle mouse 
    def handle_events(self, event):
        mouse_pos = pygame.mouse.get_pos()
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.pause_rect.collidepoint(mouse_pos):
                sfx.play_sound(sfx.click)
                return "pause"
            elif self.exit_rect.collidepoint(mouse_pos):
                sfx.play_sound(sfx.click)
                return "exit"

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE or event.key == pygame.K_p:
                sfx.play_sound(sfx.click)
                return "pause"
        return None

    # notification card
    def show_notification(self, message):
        self.notification.show(message)
    
    def hide_notification(self):
        self.notification.hide()

    # question card
    def show_question(self, question):
        self.question_card.show(question)

    def hide_question(self):
        self.question_card.hide()

    #buttons 
    def draw(self, is_paused=False):

        # Update pause symbol
        symbol = ">" if is_paused else "||"
        self.pause_rect.text = symbol

        # Draw pause button background and text
        self.pause_rect.draw(self.screen)

        # Draw pause button border
        pygame.draw.rect(
            self.screen,
            COLORS["mint"],
            self.pause_rect,
            width=2,
            border_radius=8
        )

        # Draw exit button background and text
        self.exit_rect.draw(self.screen)

        # Draw exit button border
        pygame.draw.rect(
            self.screen,
            (220, 80, 80),
            self.exit_rect,
            width=2,
            border_radius=8
        )

        # Pause reminder
        if is_paused:
            self.modal_card.draw(self.screen)

            center_x = self.modal_card.card_rect.centerx
            card_top = self.modal_card.card_rect.top
            max_width = self.modal_card.card_rect.width - 40

            title_size = 72

            while get_font(title_size, bold=True).size(t("paused"))[0] > max_width:
                title_size -= 4


            # Paused title
            paused_font = get_font(title_size, bold=True)
            paused_width, paused_height = paused_font.size(t("paused"))

            paused_text = TextRect(
                center_x - paused_width // 2,
                card_top + 60 - paused_height // 2,
                paused_width,
                paused_height,
                t("paused"),
                pygame.Color(COLORS["mint"]),
                pygame.Color(0, 0, 0, 0),
                paused_font,
                VERTICAL[CENTER],
                HORIZONTAL[CENTER]
            )

            paused_text.draw(self.screen)

            # Click ESC reminder
            reminder_text = t("click_esc")
            reminder_width, reminder_height = self.font_sub.size(reminder_text)

            reminder = TextRect(
                center_x - reminder_width // 2,
                card_top + 120 - reminder_height // 2,
                reminder_width,
                reminder_height,
                reminder_text,
                pygame.Color(COLORS["text_light"]),
                pygame.Color(0, 0, 0, 0),
                self.font_sub,
                VERTICAL[CENTER],
                HORIZONTAL[CENTER]
            )

            reminder.draw(self.screen)

            
            
        else:

            self.notification.draw()  

            self.notification.draw()
            self.question_card.draw()  

   


