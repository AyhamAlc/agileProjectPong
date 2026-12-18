#Count the rallies that result in a point for the player.
import pygame
from Shared.settings import COLORS, WIDTH
from Shared.translations import t, get_font
from Models.textrect import TextRect
from Shared.settings import CENTER_ALIGNMENT as CENTER
from Shared.settings import LEFT_ALIGNMENT as LEFT
from Shared.settings import HORIZONTAL_ALIGNMENT as HORIZONTAL
from Shared.settings import VERTICAL_ALIGNMENT as VERTICAL

#number of rallies that result in a point for the player
MILESTONES = {
    3: "rally_nice",
    5: "rally_amazing",
    7: "rally_close",
}
POPUP_TIME = 1000 #1 second

class Rally: 
    def __init__(self, screen):
        self.best = 0
        self.rally_count = 0
        self.popup_start_time = None
        self.popup_key = None#no popup to show yet

    def new_match(self):
        #for new match starts, reuse it on Replay
        self.rally_count = 0
        self.popup_key = None
        self.best = 0

    def hit(self):
        self.rally_count += 1
        if self.rally_count > self.best:
            self.best = self.rally_count
        if self.rally_count in MILESTONES:
            self.popup_key = MILESTONES[self.rally_count]
            self.popup_start_time = pygame.time.get_ticks()

    def reset(self):
        #call when a goal is scored, and the best rally is kept for the match
        self.rally_count = 0
        self.popup_key = None

    def draw(self, screen):
        """Draw the rally in the top left corner of the screen and the popup if one is active"""
        font = get_font(28, bold=True)
        rally_str = t("rally", count=self.rally_count) + " " + t("best_rally", count=self.best)

        text_width, text_height = font.size(rally_str)

        rally_text = TextRect(
            40,
            35,
            text_width,
            text_height,
            rally_str,
            pygame.Color(COLORS["text_muted"]),
            pygame.Color(0, 0, 0, 0),
            font,
            VERTICAL[CENTER],
            HORIZONTAL[LEFT]
        )

        rally_text.draw(screen)

        if self.popup_key is not None:
            #check if the popup time has expired
            if pygame.time.get_ticks() - self.popup_start_time > POPUP_TIME:
                self.popup_key = None
            else:
                #draw the popup in the center of the screen
                big_font = get_font(40, bold=True)
                popup_str = t(self.popup_key)

                popup_width, popup_height = big_font.size(popup_str)

                popup_text = TextRect(
                    WIDTH // 2 - popup_width // 2,
                    180 - popup_height // 2,
                    popup_width,
                    popup_height,
                    popup_str,
                    pygame.Color(COLORS["mint"]),
                    pygame.Color(0, 0, 0, 0),
                    big_font,
                    VERTICAL[CENTER],
                    HORIZONTAL[CENTER]
                )

                popup_text.draw(screen)

    def draw_best(self, screen):
        """Draw the best rally in the top left corner of the screen"""

        font = get_font(30, bold=True)
        best_str = t("best_rally", count=self.best)

        text_width, text_height = font.size(best_str)

        best_text = TextRect(
            WIDTH // 2 - text_width // 2,
            30 - text_height // 2,
            text_width,
            text_height,
            best_str,
            pygame.Color(COLORS["mint"]),
            pygame.Color(0, 0, 0, 0),
            font,
            VERTICAL[CENTER],
            HORIZONTAL[CENTER]
        )

        best_text.draw(screen)