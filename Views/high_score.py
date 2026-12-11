#High Score Card View   
#This one combined task 100, task 126, and task 133 related to 2P leaderboards. It should be only able to read data. Saving wins losses or streaks are done by task 133. 
# Read the saved scores from high_scores.json file and display them in a card view
#Sort them from highest to lowest and display the top 5 scores
#Open from the main menu and return to the main menu when the return button is clicked
import json
from pathlib import Path
import pygame
from Shared.settings import COLORS
from Views.card import ModalCard
from Models.textrect import TextRect
from Shared.translations import t, get_font

#BUild this file path so that it works on any computer, regardless of the current working directory
PROJECT_ROOT = Path(__file__).parent.parent
#SCORE_FILE = PROJECT_ROOT /"Data" / "high_score.sample.json"#testing the sample data when no players are available
SCORE_FILE = PROJECT_ROOT /"Data" / "scores.json" 
TIME_FILE = PROJECT_ROOT /"Data" / "times.json" 
TOP_AMOUNT = 5
WIN_SCORE = 8

class TwoPlayerLeaderboard(ModalCard):
    def __init__(self, screen):
        #change the card size wider due to the extra columns for wins, losses, and best streak
        super().__init__(screen, width=720, height=560)
        self.screen = screen
        self.font_badge = get_font(20, bold=True)
        self.font_title = get_font(40, bold=True)
        self.font_sub = get_font(22)
        self.font_th = get_font(20, bold=True)
        self.font_row = get_font(24)
        self.font_btn = get_font(24, bold=True)

        #return to main menu button
        self.btn_return = pygame.Rect(self.card_rect.centerx - 210, self.card_rect.bottom - 66, 420, 46)
        #read the file when the screen is initialized
        self.players = self.load_high_scores(SCORE_FILE)


    #load high scores from json file
    def load_high_scores(self, file_path):
        try:
            with open(file_path, "r") as f:
                data = json.load(f)  
        except (FileNotFoundError, json.JSONDecodeError):
            return []

        if not isinstance(data, dict):
            return []
        return self.process_high_scores(data)
    
    
    def process_high_scores(self, data):

        players = []
        #default value for players is an empty list, if the file is empty or not found, it will return an empty list
        for name, stats in data.items():
            #skip players with no playing record
            if isinstance(stats, list):
                scores = stats
            elif isinstance(stats, dict):
                scores = stats.get("scores", [])
            else:
                continue

            wins = 0
            losses = 0
            current_streak = 0
            best_streak = 0
            #count the number of wins and losses for each player    
            for score in scores:
                if not isinstance(score, int):
                    continue
                if score >= WIN_SCORE:
                    wins += 1
                    current_streak += 1                  
                    best_streak = max(best_streak, current_streak)    # Update best streak if current streak is higher

                else:
                    losses += 1
                    current_streak = 0

            games = wins + losses
            #avoid the win ratio dividing by 0 when the player has no wins or losses, set the win ratio to 0
            if games == 0:
                continue
            win_ratio = round(wins / games * 100)

            players.append({
                "name": name,
                "wins": wins,
                "losses": losses,
                "win_ratio": win_ratio,
                "best_streak": best_streak
            })
            #sort the players by wins, win ratio, and points in descending order
        players.sort(key=lambda p: (p["wins"],  p["win_ratio"]),reverse=True)
        return players[:TOP_AMOUNT]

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
        
        TextRect.draw_text_in(self.screen, badge_rect, t("two_player_mode"), self.font_badge, COLORS["mint"], COLORS["card_bg"])

        TextRect.draw_centered_text(self.screen, (self.card_rect.centerx, self.card_rect.top + 75), t("leaderboard"), self.font_title, COLORS["text_light"])
        TextRect.draw_centered_text(self.screen, (self.card_rect.centerx, self.card_rect.top + 105), t("beat_record"), self.font_sub, COLORS["text_muted"])


        #redraw the table header based on the x position of every column
        left = self.card_rect.left
        col_rank = left + 50
        col_player = left + 160
        col_wins = left + 380
        col_losses = left + 440
        col_rate = left + 520
        col_streak = left + 630

        #draw high score rows
        th_y = self.card_rect.top + 150
        TextRect.draw_centered_text(self.screen, (col_rank, th_y), t("rank"), self.font_th, COLORS["text_muted"])
        TextRect.draw_centered_text(self.screen, (col_player, th_y), t("player"), self.font_th, COLORS["text_muted"])
        TextRect.draw_centered_text(self.screen, (col_wins, th_y), t("wins"), self.font_th, COLORS["text_muted"])
        TextRect.draw_centered_text(self.screen, (col_losses, th_y), t("losses"), self.font_th, COLORS["text_muted"])
        TextRect.draw_centered_text(self.screen, (col_rate, th_y), t("win_rate"), self.font_th, COLORS["text_muted"])  
        TextRect.draw_centered_text(self.screen, (col_streak, th_y), t("best_streak"), self.font_th, COLORS["text_muted"])

        pygame.draw.line(self.screen, COLORS["text_muted"], (left + 40, th_y + 14), (self.card_rect.right - 30, th_y + 14), 1)

        #draw rows of high scores
        y = th_y + 45
        #show no players if there are no scores
        if not self.players:
            TextRect.draw_centered_text(self.screen, (self.card_rect.centerx, y), t("no_players"), self.font_row, COLORS["text_muted"])
        else:
            rank = 1
            for score in self.players:
                if rank == 1:
                    color  = COLORS["gold"]
                elif rank == 2:
                    color = COLORS["silver"]
                elif rank == 3:
                    color = COLORS["text_light"]
                else:
                    color = COLORS["text_light"]
                TextRect.draw_centered_text(self.screen, (col_rank, y), str(rank), self.font_row, color)
                TextRect.draw_centered_text(self.screen, (col_player, y), score.get("name", t("unknown_player")), self.font_row, COLORS["text_light"])
                TextRect.draw_centered_text(self.screen, (col_wins, y), str(score.get("wins", 0)), self.font_row, COLORS["text_light"])
                TextRect.draw_centered_text(self.screen, (col_losses, y), str(score.get("losses", 0)), self.font_row, COLORS["text_light"])
                TextRect.draw_centered_text(self.screen, (col_rate, y), str(score["win_ratio"]) + "%", self.font_row, COLORS["text_light"])
                TextRect.draw_centered_text(self.screen, (col_streak, y), str(score.get("best_streak", 0)), self.font_row, COLORS["text_light"])
                y += 40
                rank += 1

        #draw return button
        pygame.draw.rect(self.screen, COLORS["mint"], self.btn_return, border_radius=8)
        TextRect.draw_text_in(self.screen, self.btn_return, t("return_to_menu"), self.font_btn, COLORS["text_dark"], (0, 0, 0, 0))
##task 127 can open this screen from the main menu and return to the main menu when the return button is clicked.
    def run(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    raise SystemExit
                action = self.handle_event(event)
                if action == "menu":
                    running = False

            self.screen.fill(COLORS["bg_color"])
            self.draw()
            pygame.display.flip()
            
class HighScoreModeSelection(ModalCard):
    def __init__(self, screen):
        super().__init__(screen, width=560, height=560)
        self.screen = screen

        self.font_title = pygame.font.SysFont(None, 40, bold=True)
        self.font_sub = pygame.font.SysFont(None, 22)
        self.font_btn = pygame.font.SysFont(None, 24, bold=True)
        
        # Single-player button
        self.btn_single = pygame.Rect(self.card_rect.centerx - 170, self.card_rect.top + 190, 340, 55)

        # Two-player button
        self.btn_two = pygame.Rect(self.card_rect.centerx - 170, self.card_rect.top + 270, 340, 55)    
        
        #Return to menu button
        self.btn_return = pygame.Rect(self.card_rect.centerx - 170, self.card_rect.bottom - 80, 340, 45)       
        
    # Handle button clicks
    def handle_event(self, event):

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:

            if self.btn_single.collidepoint(event.pos):
                return "single_player"

            if self.btn_two.collidepoint(event.pos):
                return "two_player"

            if self.btn_return.collidepoint(event.pos):
                return "menu"

        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            return "menu"

        return None
    
     # Draw the selection screen
    def draw(self):

        super().draw(self.screen)

        TextRect.draw_centered_text(
            self.screen,
            (self.card_rect.centerx, self.card_rect.top + 90),
            t("high_scores"),
            self.font_title,
            COLORS["text_light"]
        )

        TextRect.draw_centered_text(
            self.screen,
            (self.card_rect.centerx, self.card_rect.top + 130),
            t("choose_mode"),
            self.font_sub,
            COLORS["text_muted"]
        )

        # Single-player button
        pygame.draw.rect(
            self.screen, COLORS["mint"],
            self.btn_single, border_radius=8
        )

        TextRect.draw_text_in(
            self.screen, self.btn_single,
            t("single_player_mode"), self.font_btn,
            COLORS["text_dark"], (0, 0, 0, 0)
        )

        # Two-player button
        pygame.draw.rect(
            self.screen, COLORS["mint"],
            self.btn_two, border_radius=8
        )

        TextRect.draw_text_in(
            self.screen, self.btn_two,
            t("two_player_mode"), self.font_btn,
            COLORS["text_dark"], (0, 0, 0, 0)
        )
        
        # Return button
        pygame.draw.rect(
            self.screen, COLORS["btc_sec"],
            self.btn_return, border_radius=8
        )

        TextRect.draw_text_in(
            self.screen, self.btn_return,
            t("return_to_menu"), self.font_btn,
            COLORS["text_light"], (0, 0, 0, 0)
        )


    # Run the selection screen
    def run(self):

        while True:

            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    pygame.quit()
                    raise SystemExit

                action = self.handle_event(event)

                if action is not None:
                    return action

            self.screen.fill(COLORS["bg_color"])

            self.draw()

            pygame.display.flip()

class SinglePlayerHighScore(ModalCard):
    def __init__(self, screen):
        super().__init__(screen, width=720, height=560)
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
        self.players = self.load_times(TIME_FILE)

    def run(self, surface):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    raise SystemExit
                action = self.handle_event(event)
                if action == "menu":
                    running = False

            self.screen.fill(COLORS["bg_color"])
            self.draw(surface)
            pygame.display.flip()

    def process_times(self, data):
        players = []
        for name, times in data.items():
            if not isinstance(times, list):
                continue
            # Filter out non-numeric times
            valid_times = [x for x in times if isinstance(x, (int, float))]
            if not valid_times:
                continue
            best_time = max(valid_times)
            players.append({
                "name": name,
                "best_time": best_time
            })
        # Sort players by best time (descending)
        players.sort(key=lambda p: p["best_time"], reverse=True)
        return players[:TOP_AMOUNT] 

    def load_times(self, file_path):
        try:
            with open(file_path, "r") as f:
                data = json.load(f)  
        except (FileNotFoundError, json.JSONDecodeError):
            return []

        if not isinstance(data, dict):
            return []
        return self.process_times(data)

    def draw(self, surface):
        super().draw(surface)

        # Draw title
        badge_rect = pygame.Rect(0, 0, 200, 26)
        badge_rect.center = (self.card_rect.centerx, self.card_rect.top + 32)
        pygame.draw.rect(surface, COLORS["mint"], badge_rect, width=1, border_radius=13)

        TextRect.draw_text_in(surface, badge_rect, t("single_player_mode"), self.font_badge, COLORS["mint"], COLORS["card_bg"])

        TextRect.draw_centered_text(surface, (self.card_rect.centerx, self.card_rect.top + 75), t("leaderboard"), self.font_title, COLORS["text_light"])
        TextRect.draw_centered_text(surface, (self.card_rect.centerx, self.card_rect.top + 105), t("beat_record"), self.font_sub, COLORS["text_muted"])

        # Draw table header
        left = self.card_rect.left
        col_rank = left + 50
        col_player = left + 160
        col_time = left + 380

        th_y = self.card_rect.top + 150
        TextRect.draw_centered_text(surface, (col_rank, th_y), t("rank"), self.font_th, COLORS["text_muted"])
        TextRect.draw_centered_text(surface, (col_player, th_y), t("player"), self.font_th, COLORS["text_muted"])
        TextRect.draw_centered_text(surface, (col_time, th_y), t("best_time"), self.font_th, COLORS["text_muted"])

        pygame.draw.line(surface, COLORS["text_muted"], (left + 40, th_y + 14), (self.card_rect.right - 30, th_y + 14), 1)

        # Draw rows of high scores
        y = th_y + 45
        if not self.players:
            TextRect.draw_centered_text(surface, (self.card_rect.centerx, y), t("no_players"), self.font_row, COLORS["text_muted"])
        else:
            rank = 1
            for score in self.players:
                if rank == 1:
                    color = COLORS["gold"]
                elif rank == 2:
                    color = COLORS["silver"]
                elif rank == 3:
                    color = COLORS["text_light"]
                else:
                    color = COLORS["text_light"]
                TextRect.draw_centered_text(surface, (col_rank, y), str(rank), self.font_row, color)
                TextRect.draw_centered_text(surface, (col_player, y), score.get("name", t("unknown_player")), self.font_row, COLORS["text_light"])
                TextRect.draw_centered_text(surface, (col_time, y), f"{score.get('best_time', 0):.2f} s", self.font_row, COLORS["text_light"])
                y += 40
                rank += 1

        #draw return button
        pygame.draw.rect(self.screen, COLORS["mint"], self.btn_return, border_radius=8)
        TextRect.draw_text_in(self.screen, self.btn_return, t("return_to_menu"), self.font_btn, COLORS["text_dark"], (0, 0, 0, 0))

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.btn_return.collidepoint(event.pos):
                return "menu"
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            return "menu"
        return None
