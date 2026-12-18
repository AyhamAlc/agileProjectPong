#This includes interactive components for the HUD (Heads-Up Display) in the game. It handles the display of player stats, inventory, and other relevant information during gameplay.
#Now it has pause and quit buttons. 

import pygame
from Shared.settings import COLORS, WIDTH, HEIGHT
from Shared.translations import t, get_font

from Views.card import ModalCard, NotificationCard, QuestionCard

from Models.textrect import TextRect
from Shared.sfx import sfx

class HUD:
    #The HUD includes pause, quit and pause reminder after pressing pause. It also prompts the user to press spacebar to serve. 
    def __init__(self, screen):
        self.screen = screen
        #font basic 
        self.font = pygame.font.SysFont(None, 28, bold=True) #used for button > sign
        self.font_big = pygame.font.SysFont(None, 72, bold=True) #used for text 
        self.font_sub = pygame.font.SysFont(None,32)
        #button size
        self.pause_rect = pygame.Rect(1140, 20, 50, 40)
        self.exit_rect = pygame.Rect(1205, 20, 50, 40)
        #pop up cards 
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
    def draw(self,is_paused=False):
        #draw pause buttons
        pygame.draw.rect(self.screen,COLORS["btc_sec"], self.pause_rect,border_radius=8)
        pygame.draw.rect(self.screen, COLORS["mint"],self.pause_rect,width=2,border_radius=8)

        symbol = ">" if is_paused else "||"
        txt_pause = self.font.render(symbol, True, COLORS["mint"])
        self.screen.blit(txt_pause,txt_pause.get_rect(center=self.pause_rect.center))

        #draw exit buttons
        pygame.draw.rect(self.screen, COLORS["btc_sec"], self.exit_rect, border_radius=8)
        pygame.draw.rect(self.screen,(220,80,80), self.exit_rect,width=2,border_radius=8)
        TextRect.draw_text_in(self.screen, self.exit_rect, "X", self.font, (220,80,80), (0, 0, 0, 0))
        #reminder after pressing pause button
        if is_paused:
            self.modal_card.draw(self.screen)
            center_x = self.modal_card.card_rect.centerx
            card_top = self.modal_card.card_rect.top
            max_width = self.modal_card.card_rect.width - 40
            title_size = 72
            while get_font(title_size, bold=True).size(t("paused"))[0] > max_width:
                title_size -= 4
            TextRect.draw_centered_text(self.screen, (center_x, card_top + 60), t("paused"), get_font(title_size, bold=True), COLORS["mint"])  # was self.font_big
            TextRect.draw_centered_text(self.screen, (center_x, card_top + 120), t("click_esc"), get_font(32), COLORS["text_light"])  # was self.font_sub
        else:

            self.notification.draw()  

            self.notification.draw()
            self.question_card.draw()  

   

