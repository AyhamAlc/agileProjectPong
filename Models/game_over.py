from Shared.settings import (COLORS, HORIZONTAL_ALIGNMENT as HORIZONTAL
                            ,VERTICAL_ALIGNMENT as VERTICAL
                            ,CENTER_ALIGNMENT as CENTER)
import pygame
from Models.textrect import TextRect
from Shared.translations import t, get_font
from Shared.sfx import SFX, sfx

class GameOverScreen:
    """
    The content to render on game over
    """
    def __init__(self, screen: pygame.Surface, winner_name: str, is_single_player:bool=False, time_ms:int=None) -> None:
        """
        Initialize the game-over screen

        Args:
            screen(pygame.Surface): surface on which the screen is drawn
            winner_name(str): default player 1, player 2, or input string
            is_single_player(bool): default = false
            time_ms(int): default = None 
        """
        self.screen = screen
        self.winner_name = winner_name
        self.is_single_player = is_single_player
        self.time_ms = time_ms

        # Safe Font initialization
        if not pygame.font.get_init():
            pygame.font.init()
        
        self.font_title = pygame.font.SysFont(None, 40, bold=True)
        self.font_normal = pygame.font.SysFont(None, 22)
        self.font_small = pygame.font.SysFont(None, 18)

       #create a dark, semi-transparent overlay to cover the game when it shows up by SRCALPHA
        self.overlay = pygame.Surface((1280,720), pygame.SRCALPHA)
        self.overlay.fill((11,16,32,215))

       #create the main card rec
        self.card_rect = pygame.Rect(390, 90, 500, 540)

       #set up buttons
        self.btn_w = 420
        self.btn_h = 46
       #make sure the buttons are centered in the card
        btn_x =self.card_rect.centerx - self.btn_w // 2

        #define the clickable areas for the buttons
        self.replay_rect = pygame.Rect(btn_x, 420, self.btn_w, self.btn_h)
        self.menu_rect = pygame.Rect(btn_x, 480, self.btn_w, self.btn_h)
        self.quit_rect = pygame.Rect(btn_x, 540, self.btn_w, self.btn_h)

    def handle_events(self, event: pygame.Event) -> str | None:
        """
        Get action string based on event

        Args:
            event(pygame.Event): the event to handle
        
        Returns:
            Action string (str | None): the action string accosiated with the event, or None
        """
        #MOUNSECLICKS 1 means that left click 
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mouse_pos = pygame.mouse.get_pos()
            if self.replay_rect.collidepoint(mouse_pos):
                sfx.play_sound(sfx.click)
                return "replay"
            elif self.menu_rect.collidepoint(mouse_pos):
                sfx.play_sound(sfx.click)
                return "menu"
            elif self.quit_rect.collidepoint(mouse_pos):
                sfx.play_sound(sfx.click)
                return "quit"
        #KEYBOARD INPUTS
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                return "replay"
            elif event.key == pygame.K_m:
                return "menu"
            elif event.key == pygame.K_q:
                return "quit"
        
        return None

    def draw(self) -> None:
        """
        Draw the game over screen on self.screen
        """
        self.screen.blit(self.overlay, (0, 0))
        pygame.draw.rect(self.screen, COLORS["card_bg"], self.card_rect,border_radius=16)
        pygame.draw.rect(self.screen, COLORS["card_border"], self.card_rect, width=2, border_radius=16)

        #draw the top badge("Game Over")
        badge_rect = pygame.Rect(0,0,240,26)
        badge_rect.center = (self.card_rect.centerx,self.card_rect.top + 32)
        pygame.draw.rect(self.screen, COLORS["mint"], badge_rect, width=1, border_radius=12)

        TextRect.draw_text_in(
            self.screen,
            badge_rect,
            t("game_over"),
            get_font(18),
            COLORS["mint"],
            COLORS["card_bg"],
        )

        #draw the title
        title_str = t("winner_title", name=self.winner_name)
        if self.is_single_player:
            title_str = t("missed_ball")
        title_rect = get_font(40, bold=True).render(title_str, True, COLORS["text_light"]).get_rect(  # was self.font_title
            center=(self.card_rect.centerx, self.card_rect.top + 80))
        TextRect.draw_text_in(
            self.screen,
            title_rect,
            title_str,
            get_font(40, bold=True),
            COLORS["text_light"],
            COLORS["card_bg"],
        )

        # draw the winner text
        winner_str = t("winner_message", name=self.winner_name)
        if self.is_single_player:
            winner_str = t("survived_time", seconds=self.time_ms // 1000)
        winner_rect = get_font(22).render(winner_str, True, COLORS["mint"]).get_rect(  # was self.font_normal
            center=(self.card_rect.centerx, self.card_rect.top + 120))
        TextRect.draw_text_in(
            self.screen,
            winner_rect,
            winner_str,
            get_font(22),
            COLORS["mint"],
            COLORS["card_bg"],
        )
        
        mouse_pos = pygame.mouse.get_pos()

        #replay button 
        #if mouse is inside the button area, change the color to hover color
        is_replay_hover = self.replay_rect.collidepoint(mouse_pos)
        replay_bg = COLORS["mint_hover"] if is_replay_hover else COLORS["mint"]
        pygame.draw.rect(self.screen, replay_bg, self.replay_rect, border_radius=8)
        TextRect.draw_text_in(
            self.screen,
            self.replay_rect,
            t("replay"),
            get_font(22),
            COLORS["text_dark"],
            (0, 0, 0, 0)  # Transparent background for the text (to keep the rounded corners of the button visible)
        )

        #main menu button 
        is_menu_hover = self.menu_rect.collidepoint(mouse_pos)
        menu_bg = COLORS["btc_hover"] if is_menu_hover else COLORS["btc_sec"]
        pygame.draw.rect(self.screen, menu_bg, self.menu_rect, border_radius=8)
        pygame.draw.rect(self.screen, COLORS["btc_border"], self.menu_rect, width=1, border_radius=8)
        TextRect.draw_text_in(
            self.screen,
            self.menu_rect,
            t("main_menu"),
            get_font(22),
            COLORS["text_light"],
            (0, 0, 0, 0)  # Transparent background for the text (to keep the rounded corners of the button visible),
        )

        #quit button
        is_quit_hover = self.quit_rect.collidepoint(mouse_pos)
        quit_bg = COLORS["btc_hover"] if is_quit_hover else COLORS["btc_sec"]
        pygame.draw.rect(self.screen, quit_bg, self.quit_rect, border_radius=8)
        pygame.draw.rect(self.screen, COLORS["btc_border"], self.quit_rect, width=1, border_radius=8)
        TextRect.draw_text_in(
            self.screen,
            self.quit_rect,
            t("quit"),
            get_font(22),
            COLORS["text_light"],
            (0, 0, 0, 0)  # Transparent background for the text (to keep the rounded corners of the button visible)
        )