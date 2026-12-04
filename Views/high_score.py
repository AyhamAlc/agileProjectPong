#High Score Card View   
#Read the saved scores from a json file and display them in a card view
#Sort them from highest to lowest and display the top 5 scores
#Open from the main menu and return to the main menu when the return button is clicked
import os
import json
import pygame
from Shared.settings import COLORS
from Views.card import ModalCard
from Models.textrect import TextRect

SCORE_FILE = "Data/high_scores.json"
TOP_AMOUNT = 5

class HighScoreCard(ModalCard):
    def __init__(self, screen):
        super().__init__(screen, width=560, height=560)
        self.screen = screen
        self.font_badge = pygame.font.SysFont(None, 20, bold=True)
        self.font_title = pygame.font.SysFont(None, 40, bold=True)
        self.font_sub = pygame.font.SysFont(None, 22)
        self.font_th = pygame.font.SysFont(None, 20, bold=True)
        self.font_row = pygame.font.SysFont(None, 24)
        self.font_btn = pygame.font.SysFont(None, 24, bold=True)

        #return to main menu button
        self.btn_return = pygame.Rect(self.card_rect.centerx - 210, self.card_rect.bottom - 66, 420, 46)
        #read the file when the screen is initialized
        self.scores = self.load_high_scores(SCORE_FILE)


    #load high scores from json file
    def load_high_scores(self, SCORE_FILE):
        if not os.path.exists(SCORE_FILE):
            return []
        try:
            with open(SCORE_FILE, "r") as f:
                data = json.load(f)
                formatted_scores = []
                for name, score_list in data.items():
                    if score_list:
                        max_score = max(score_list)
                        formatted_scores.append({"name": name, "points": max_score})
                #sort the scores from highest to lowest
                formatted_scores.sort(key=lambda x: x["points"], reverse=True)
                return formatted_scores[:TOP_AMOUNT]
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    #handle event of returning back to main menu
    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.btn_return.collidepoint(event.pos):
                return "menu"
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            return "menu"
        return None 

    #draw the high score card
    def draw(self):
        super().draw(self.screen)

        
        #draw title
        badge_rect = pygame.Rect(0,0,200,26)
        badge_rect.center = (self.card_rect.centerx, self.card_rect.top + 32)
        pygame.draw.rect(self.screen, COLORS["mint"], badge_rect, width=1, border_radius=13)
        
        TextRect.draw_text_in(self.screen, badge_rect, "High Scores", self.font_badge, COLORS["mint"], COLORS["card_bg"])

        TextRect.draw_centered_text(self.screen, (self.card_rect.centerx, self.card_rect.top + 75), "High Scores", self.font_title, COLORS["text_light"])
        TextRect.draw_centered_text(self.screen, (self.card_rect.centerx, self.card_rect.top + 105), "Top match results", self.font_sub, COLORS["text_muted"])

        #draw high score rows
        th_y = self.card_rect.top + 140
        self.screen.blit(self.font_th.render("Rank", True, COLORS["text_muted"]), (self.card_rect.left + 50, th_y))
        self.screen.blit(self.font_th.render("Player", True, COLORS["text_muted"]), (self.card_rect.left + 160, th_y))
        self.screen.blit(self.font_th.render("Points", True, COLORS["text_muted"]), (self.card_rect.right - 120, th_y))         
        pygame.draw.line(self.screen, COLORS["text_muted"], (self.card_rect.left + 40, th_y + 24), (self.card_rect.right - 40, th_y + 24), 1)

        #draw rows of high scores
        y = th_y + 40
        rank = 1
        #show no players if there are no scores
        if not self.scores:
            TextRect.draw_centered_text(self.screen, (self.card_rect.centerx, y), "No players yet", self.font_row, COLORS["text_muted"])
        else:
            rank = 1
            for score in self.scores:
                if rank == 1:
                    color  = COLORS["gold"]
                elif rank == 2:
                    color = COLORS["silver"]
                elif rank == 3:
                    color = COLORS["text_light"]
                else:
                    color = COLORS["text_light"]
                TextRect.draw_centered_text(self.screen, (self.card_rect.left + 80, y), str(rank), self.font_row, color)
                TextRect.draw_centered_text(self.screen, (self.card_rect.left + 240, y), score.get("name", "Unknown"), self.font_row, COLORS["text_light"])
                TextRect.draw_centered_text(self.screen, (self.card_rect.right - 80, y), str(score.get("points", 0)), self.font_row, COLORS["text_light"])
                y += 40
                rank += 1

        #draw return button
        pygame.draw.rect(self.screen, COLORS["mint"], self.btn_return, border_radius=8)
        TextRect.draw_text_in(self.screen, self.btn_return, "Return to Menu", self.font_btn, COLORS["text_dark"], (0, 0, 0, 0))