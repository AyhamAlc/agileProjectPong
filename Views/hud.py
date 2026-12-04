#This includes interactive components for the HUD (Heads-Up Display) in the game. It handles the display of player stats, inventory, and other relevant information during gameplay.
#Now it has pause and quit buttons. 

import pygame
from Shared.settings import COLORS, WIDTH, HEIGHT

class HUD:
    #The HUD includes pause, quit and pause reminder after pressing pause. 
    def __init__(self, screen):
        self.screen = screen
        self.screenwidth = screen.get_width()
        self.screenheight = screen.get_height()

        #font basic 
        self.font = pygame.font.SysFont(None, 28, bold=True) #used for button > sign
        self.font_big = pygame.font.SysFont(None, 72, bold=True) #used for text 
        self.font_sub = pygame.font.SysFont(None,32)
        #button size
        self.pause_rect = pygame.Rect(1140, 20, 50, 40)
        self.exit_rect = pygame.Rect(1205, 20, 50, 40)

    #handle mouse 
    def handle_events(self, event):
        mouse_pos = pygame.mouse.get_pos()
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.pause_rect.collidepoint(mouse_pos):
                return "pause"
            elif self.exit_rect.collidepoint(mouse_pos):
                return "exit"

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE or event.key == pygame.K_p:
                return "pause"
        return None
    #buttons 
    def draw(self,is_paused=False):

        pygame.draw.rect(self.screen,COLORS["btc_sec"], self.pause_rect,border_radius=8)
        pygame.draw.rect(self.screen, COLORS["mint"],self.pause_rect,width=2,border_radius=8)

        symbol = ">" if is_paused else "||"
        txt_pause = self.font.render(symbol, True, COLORS["mint"])
        self.screen.blit(txt_pause,txt_pause.get_rect(center=self.pause_rect.center))

        pygame.draw.rect(self.screen, COLORS["btc_sec"], self.exit_rect, border_radius=8)
        pygame.draw.rect(self.screen,(220,80,80), self.exit_rect,width=2,border_radius=8)

        txt_exit = self.font.render("X", True, (220,80,80))
        self.screen.blit(txt_exit,txt_exit.get_rect(center=self.exit_rect.center))

        #reminder after pressing pause button
        if is_paused:
            overlay = pygame.Surface(self.screen.get_size(), pygame.SRCALPHA)
            overlay.fill((11,16,32,180))
            self.screen.blit(overlay,(0,0))

            txt_title = self.font_big.render("GAME PAUSED", True, COLORS["mint"])
            txt_hint = self.font_sub.render("Click > or press ESC to resume", True, COLORS["text_light"])
            self.screen.blit(txt_title, txt_title.get_rect(center=(self.screen.get_width() // 2, 320)))
            self.screen.blit(txt_hint,txt_hint.get_rect(center = (self.screen.get_width() //2 , 370)))
                


