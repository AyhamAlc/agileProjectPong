from Shared.settings import (COLORS, HORIZONTAL_ALIGNMENT as HORIZONTAL
                            ,VERTICAL_ALIGNMENT as VERTICAL
                            ,CENTER_ALIGNMENT as CENTER)
import pygame
from Models.textrect import TextRect
from Shared.translations import t, get_font
from Shared.sfx import sfx

class GameOverScreen:
    """
    The content to render on game over
    """
    def __init__(self, screen: pygame.Surface, winner_name: str, is_single_player:bool=False, time_ms:int=None, names:dict=None, score:dict=None, best_rally:int=None, question:str=None) -> None:
        """
        Initialize the game-over screen

        Args:
            screen(pygame.Surface): surface on which the screen is drawn
            winner_name(str): default player 1, player 2, or input string
            is_single_player(bool): default = false
            time_ms(int): default = None 
            name(dict):player names{"left": "Player 1", "right": "Player 2"}, default = None
            score(dict):final score{"left": 0, "right": 0}, default = None
            best_rally(int):best rally count, default = None
            question(str):question to ask the player, default = None
        """
        self.screen = screen
        self.winner_name = winner_name
        self.is_single_player = is_single_player
        self.names = names if names is not None else {"left": "", "right": ""}
        self.score = score if score is not None else {"left": 0, "right": 0}
        self.time_ms = time_ms
        self.best_rally = best_rally if best_rally else 0
        self.question = question if question else ""


        # Safe Font initialization
        if not pygame.font.get_init():
            pygame.font.init()

       #create a dark, semi-transparent overlay to cover the game when it shows up by SRCALPHA
        self.overlay = pygame.Surface((1280,720), pygame.SRCALPHA)
        self.overlay.fill((11,16,32,215))

       #create the main card rec
        if self.is_single_player:
            question_rect_top = 220
        else:
            question_rect_top = 290
        self.question_rect = pygame.Rect(430, question_rect_top, 420, 130)
        

       #set up buttons
        self.btn_w = 420
        self.btn_h = 46
       #make sure the buttons are centered in the card
        btn_x = 640 - self.btn_w // 2

        #define the clickable areas for the buttons
        first_btn_y = self.question_rect.bottom + 20
        self.replay_rect = pygame.Rect(btn_x, first_btn_y, self.btn_w, self.btn_h)
        self.menu_rect = pygame.Rect(btn_x, first_btn_y + 60, self.btn_w, self.btn_h)
        self.quit_rect = pygame.Rect(btn_x, first_btn_y + 120, self.btn_w, self.btn_h)
        self.card_rect = pygame.Rect(390, 60, 500, self.quit_rect.bottom + 30 - 60)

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

        # Draw the top badge ("Game Over")
        badge_rect = TextRect(
            self.card_rect.centerx - 120,
            self.card_rect.top + 19,
            240,
            26,
            t("game_over"),
            pygame.Color(COLORS["mint"]),
            pygame.Color(COLORS["card_bg"]),
            get_font(18),
            VERTICAL[CENTER],
            HORIZONTAL[CENTER]
        )

        badge_rect.draw(self.screen)

        pygame.draw.rect(
            self.screen,
            COLORS["mint"],
            badge_rect,
            width=1,
            border_radius=12
        )
        #draw the title
        title_str = t("winner_title", name=self.winner_name)
        if self.is_single_player:
            title_str = t("missed_ball")
        title_font = get_font(40, bold=True)
        title_width, title_height = title_font.size(title_str)

        title_rect = TextRect(
            self.card_rect.centerx - title_width // 2,
            self.card_rect.top + 80 - title_height // 2,
            title_width,
            title_height,
            title_str,
            pygame.Color(COLORS["text_light"]),
            pygame.Color(0, 0, 0, 0),
            title_font,
            VERTICAL[CENTER],
            HORIZONTAL[CENTER]
        )

        title_rect.draw(self.screen)

        # Draw the winner text
        winner_str = t("winner_message", name=self.winner_name)

        if self.is_single_player:
            winner_str = t("survived_time", seconds=self.time_ms // 1000)

        winner_font = get_font(22)
        winner_width, winner_height = winner_font.size(winner_str)

        winner_rect = TextRect(
            self.card_rect.centerx - winner_width // 2,
            self.card_rect.top + 120 - winner_height // 2,
            winner_width,
            winner_height,
            winner_str,
            pygame.Color(COLORS["mint"]),
            pygame.Color(0, 0, 0, 0),
            winner_font,
            VERTICAL[CENTER],
            HORIZONTAL[CENTER]
        )

        winner_rect.draw(self.screen)

        #final score in 2p mode
        if not self.is_single_player:
            score_str = f"{self.names['left']} {self.score['left']} - {self.score['right']} {self.names['right']}"
            score_rect = TextRect(
                self.card_rect.left + 4,
                self.card_rect.top + 145,
                self.card_rect.width - 8,
                34,
                score_str,
                pygame.Color(COLORS["text_light"]),
                pygame.Color(0, 0, 0, 0),
                get_font(30, bold=True),
                VERTICAL[CENTER],
                HORIZONTAL[CENTER]
            )

            score_rect.draw(self.screen)

        #best rally in 2p mode
        if not self.is_single_player:
            best_rally_rect = TextRect(
                self.card_rect.left,
                self.card_rect.top + 188,
                self.card_rect.width - 8,
                26,
                t("best_rally", count=self.best_rally),
                pygame.Color(COLORS["mint"]),
                pygame.Color(0, 0, 0, 0),
                get_font(22),
                VERTICAL[CENTER],
                HORIZONTAL[CENTER]
            )

            best_rally_rect.draw(self.screen)

        #random questions to ask in the box
        if self.question:
            pygame.draw.rect(self.screen, COLORS["btc_sec"], self.question_rect, border_radius=10)
            pygame.draw.rect(self.screen, COLORS["mint"], self.question_rect, width=1, border_radius=10)
            question_title_font = get_font(18, bold=True)
            question_title = t("question_title")
            question_title_width, question_title_height = question_title_font.size(question_title)

            question_title_rect = TextRect(
                self.question_rect.centerx - question_title_width // 2,
                self.question_rect.top + 22 - question_title_height // 2,
                question_title_width,
                question_title_height,
                question_title,
                pygame.Color(COLORS["text_muted"]),
                pygame.Color(0, 0, 0, 0),
                question_title_font,
                VERTICAL[CENTER],
                HORIZONTAL[CENTER]
            )

            question_title_rect.draw(self.screen)
        #wrap long text into two more lines
            question_font = get_font(28, bold=True)

            question_text = TextRect(
                self.question_rect.left,
                self.question_rect.top + 28,
                self.question_rect.width,
                self.question_rect.height - 28,
                self.question,
                pygame.Color(COLORS["text_light"]),
                pygame.Color(0, 0, 0, 0),
                question_font,
                VERTICAL[CENTER],
                HORIZONTAL[CENTER],
                wrap_text=True,
                padding=(0, 20, 0, 20)
            )

            question_text.draw(self.screen)

        mouse_pos = pygame.mouse.get_pos()
        # Replay button background
        is_replay_hover = self.replay_rect.collidepoint(mouse_pos)
        replay_bg = COLORS["mint_hover"] if is_replay_hover else COLORS["mint"]
        pygame.draw.rect(self.screen, replay_bg, self.replay_rect, border_radius=8)

        # Main menu button background
        is_menu_hover = self.menu_rect.collidepoint(mouse_pos)
        menu_bg = COLORS["btc_hover"] if is_menu_hover else COLORS["btc_sec"]
        pygame.draw.rect(self.screen, menu_bg, self.menu_rect, border_radius=8)
        pygame.draw.rect(self.screen, COLORS["btc_border"], self.menu_rect, width=1, border_radius=8)

        # Quit button background
        is_quit_hover = self.quit_rect.collidepoint(mouse_pos)
        quit_bg = COLORS["btc_hover"] if is_quit_hover else COLORS["btc_sec"]
        pygame.draw.rect(self.screen, quit_bg, self.quit_rect, border_radius=8)
        pygame.draw.rect(self.screen, COLORS["btc_border"], self.quit_rect, width=1, border_radius=8)

        #replay button 
        #if mouse is inside the button area, change the color to hover color
        replay_text = TextRect(
            self.replay_rect.left,
            self.replay_rect.top,
            self.replay_rect.width,
            self.replay_rect.height,
            t("replay"),
            pygame.Color(COLORS["text_dark"]),
            pygame.Color(0, 0, 0, 0),
            get_font(22),
            VERTICAL[CENTER],
            HORIZONTAL[CENTER]
        )

        replay_text.draw(self.screen)
        

        #main menu button 
        menu_text = TextRect(
            self.menu_rect.left,
            self.menu_rect.top,
            self.menu_rect.width,
            self.menu_rect.height,
            t("main_menu"),
            pygame.Color(COLORS["text_light"]),
            pygame.Color(0, 0, 0, 0),
            get_font(22),
            VERTICAL[CENTER],
            HORIZONTAL[CENTER]
        )

        menu_text.draw(self.screen)

        #quit button
        quit_text = TextRect(
            self.quit_rect.left,
            self.quit_rect.top,
            self.quit_rect.width,
            self.quit_rect.height,
            t("quit"),
            pygame.Color(COLORS["text_light"]),
            pygame.Color(0, 0, 0, 0),
            get_font(22),
            VERTICAL[CENTER],
            HORIZONTAL[CENTER]
        )

        quit_text.draw(self.screen)