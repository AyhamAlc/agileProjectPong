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
from Shared.settings import CENTER_ALIGNMENT as CENTER
from Shared.settings import HORIZONTAL_ALIGNMENT as HORIZONTAL
from Shared.settings import VERTICAL_ALIGNMENT as VERTICAL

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
        self.btn_return = TextRect(
            self.card_rect.centerx - 210,
            self.card_rect.bottom - 66,
            420,
            46,
            t("return_to_menu"),
            pygame.Color(COLORS["text_dark"]),
            pygame.Color(COLORS["mint"]),
            self.font_btn,
            VERTICAL[CENTER],
            HORIZONTAL[CENTER]
        )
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

        # Draw title badge
        badge_rect = TextRect(
            self.card_rect.centerx - 100,
            self.card_rect.top + 19,
            200,
            26,
            t("two_player_mode"),
            pygame.Color(COLORS["mint"]),
            pygame.Color(COLORS["card_bg"]),
            self.font_badge,
            VERTICAL[CENTER],
            HORIZONTAL[CENTER]
        )

        pygame.draw.rect(
            self.screen,
            COLORS["mint"],
            badge_rect,
            width=1,
            border_radius=13
        )

        badge_rect.draw(self.screen)

        # Draw title
        title_text = t("leaderboard")
        title_width, title_height = self.font_title.size(title_text)

        title = TextRect(
            self.card_rect.centerx - title_width // 2,
            self.card_rect.top + 75 - title_height // 2,
            title_width,
            title_height,
            title_text,
            pygame.Color(COLORS["text_light"]),
            pygame.Color(0, 0, 0, 0),
            self.font_title,
            VERTICAL[CENTER],
            HORIZONTAL[CENTER]
        )
        title.draw(self.screen)

        # Draw subtitle
        subtitle_text = t("beat_record")
        sub_width, sub_height = self.font_sub.size(subtitle_text)

        subtitle = TextRect(
            self.card_rect.centerx - sub_width // 2,
            self.card_rect.top + 105 - sub_height // 2,
            sub_width,
            sub_height,
            subtitle_text,
            pygame.Color(COLORS["text_muted"]),
            pygame.Color(0, 0, 0, 0),
            self.font_sub,
            VERTICAL[CENTER],
            HORIZONTAL[CENTER]
        )
        subtitle.draw(self.screen)

        # Table column positions
        left = self.card_rect.left
        col_rank = left + 50
        col_player = left + 160
        col_wins = left + 380
        col_losses = left + 440
        col_rate = left + 520
        col_streak = left + 630

        # Draw table headers
        th_y = self.card_rect.top + 150

        headers = [
            (col_rank, t("rank")),
            (col_player, t("player")),
            (col_wins, t("wins")),
            (col_losses, t("losses")),
            (col_rate, t("win_rate")),
            (col_streak, t("best_streak"))
        ]

        for x, text in headers:
            width, height = self.font_th.size(text)

            header = TextRect(
                x - width // 2,
                th_y - height // 2,
                width,
                height,
                text,
                pygame.Color(COLORS["text_muted"]),
                pygame.Color(0, 0, 0, 0),
                self.font_th,
                VERTICAL[CENTER],
                HORIZONTAL[CENTER]
            )
            header.draw(self.screen)

        pygame.draw.line(
            self.screen,
            COLORS["text_muted"],
            (left + 40, th_y + 14),
            (self.card_rect.right - 30, th_y + 14),
            1
        )

        # Draw player rows
        y = th_y + 45

        if not self.players:
            text = t("no_players")
            width, height = self.font_row.size(text)

            no_players_text = TextRect(
                self.card_rect.centerx - width // 2,
                y - height // 2,
                width,
                height,
                text,
                pygame.Color(COLORS["text_muted"]),
                pygame.Color(0, 0, 0, 0),
                self.font_row,
                VERTICAL[CENTER],
                HORIZONTAL[CENTER]
            )
            no_players_text.draw(self.screen)

        else:
            rank = 1

            for score in self.players:

                if rank == 1:
                    color = COLORS["gold"]
                elif rank == 2:
                    color = COLORS["silver"]
                else:
                    color = COLORS["text_light"]

                row_data = [
                    (col_rank, str(rank), color),
                    (col_player, score.get("name", t("unknown_player")), COLORS["text_light"]),
                    (col_wins, str(score.get("wins", 0)), COLORS["text_light"]),
                    (col_losses, str(score.get("losses", 0)), COLORS["text_light"]),
                    (col_rate, str(score["win_ratio"]) + "%", COLORS["text_light"]),
                    (col_streak, str(score.get("best_streak", 0)), COLORS["text_light"])
                ]

                for x, text, text_color in row_data:
                    width, height = self.font_row.size(text)

                    row_text = TextRect(
                        x - width // 2,
                        y - height // 2,
                        width,
                        height,
                        text,
                        pygame.Color(text_color),
                        pygame.Color(0, 0, 0, 0),
                        self.font_row,
                        VERTICAL[CENTER],
                        HORIZONTAL[CENTER]
                    )
                    row_text.draw(self.screen)

                y += 40
                rank += 1

        # Draw return button
        self.btn_return.draw(self.screen)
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
        self.btn_single = TextRect(
            self.card_rect.centerx - 170,
            self.card_rect.top + 190,
            340,
            55,
            t("single_player_mode"),
            pygame.Color(COLORS["text_dark"]),
            pygame.Color(COLORS["mint"]),
            self.font_btn,
            VERTICAL[CENTER],
            HORIZONTAL[CENTER]
        )

        # Two-player button
        self.btn_two = TextRect(
            self.card_rect.centerx - 170,
            self.card_rect.top + 270,
            340,
            55,
            t("two_player_mode"),
            pygame.Color(COLORS["text_dark"]),
            pygame.Color(COLORS["mint"]),
            self.font_btn,
            VERTICAL[CENTER],
            HORIZONTAL[CENTER]
        )    
        
        #Return to menu button
        self.btn_return = TextRect(
            self.card_rect.centerx - 170,
            self.card_rect.bottom - 80,
            340,
            45,
            t("return_to_menu"),
            pygame.Color(COLORS["text_light"]),
            pygame.Color(COLORS["btc_sec"]),
            self.font_btn,
            VERTICAL[CENTER],
            HORIZONTAL[CENTER]
        )       
        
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

        # Title
        text = t("high_scores")
        width, height = self.font_title.size(text)

        title = TextRect(
            self.card_rect.centerx - width // 2,
            self.card_rect.top + 90 - height // 2,
            width,
            height,
            text,
            pygame.Color(COLORS["text_light"]),
            pygame.Color(0, 0, 0, 0),
            self.font_title,
            VERTICAL[CENTER],
            HORIZONTAL[CENTER]
        )
        title.draw(self.screen)

        # Subtitle
        text = t("choose_mode")
        width, height = self.font_sub.size(text)

        subtitle = TextRect(
            self.card_rect.centerx - width // 2,
            self.card_rect.top + 130 - height // 2,
            width,
            height,
            text,
            pygame.Color(COLORS["text_muted"]),
            pygame.Color(0, 0, 0, 0),
            self.font_sub,
            VERTICAL[CENTER],
            HORIZONTAL[CENTER]
        )
        subtitle.draw(self.screen)

        # Draw buttons
        self.btn_single.draw(self.screen)
        self.btn_two.draw(self.screen)
        self.btn_return.draw(self.screen)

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
        self.btn_return = TextRect(
            self.card_rect.centerx - 210,
            self.card_rect.bottom - 66,
            420,
            46,
            t("return_to_menu"),
            pygame.Color(COLORS["text_dark"]),
            pygame.Color(COLORS["mint"]),
            self.font_btn,
            VERTICAL[CENTER],
            HORIZONTAL[CENTER]
        )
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

        # Draw badge
        badge_rect = TextRect(
            self.card_rect.centerx - 100,
            self.card_rect.top + 19,
            200,
            26,
            t("single_player_mode"),
            pygame.Color(COLORS["mint"]),
            pygame.Color(COLORS["card_bg"]),
            self.font_badge,
            VERTICAL[CENTER],
            HORIZONTAL[CENTER]
        )

        pygame.draw.rect(
            surface,
            COLORS["mint"],
            badge_rect,
            width=1,
            border_radius=13
        )

        badge_rect.draw(surface)

        # Draw title
        text = t("leaderboard")
        width, height = self.font_title.size(text)

        title = TextRect(
            self.card_rect.centerx - width // 2,
            self.card_rect.top + 75 - height // 2,
            width,
            height,
            text,
            pygame.Color(COLORS["text_light"]),
            pygame.Color(0, 0, 0, 0),
            self.font_title,
            VERTICAL[CENTER],
            HORIZONTAL[CENTER]
        )
        title.draw(surface)

        # Draw subtitle
        text = t("beat_record")
        width, height = self.font_sub.size(text)

        subtitle = TextRect(
            self.card_rect.centerx - width // 2,
            self.card_rect.top + 105 - height // 2,
            width,
            height,
            text,
            pygame.Color(COLORS["text_muted"]),
            pygame.Color(0, 0, 0, 0),
            self.font_sub,
            VERTICAL[CENTER],
            HORIZONTAL[CENTER]
        )
        subtitle.draw(surface)

        # Table column positions
        left = self.card_rect.left
        col_rank = left + 50
        col_player = left + 160
        col_time = left + 380

        th_y = self.card_rect.top + 150

        # Draw table headers
        headers = [
            (col_rank, t("rank")),
            (col_player, t("player")),
            (col_time, t("best_time"))
        ]

        for x, text in headers:
            width, height = self.font_th.size(text)

            header = TextRect(
                x - width // 2,
                th_y - height // 2,
                width,
                height,
                text,
                pygame.Color(COLORS["text_muted"]),
                pygame.Color(0, 0, 0, 0),
                self.font_th,
                VERTICAL[CENTER],
                HORIZONTAL[CENTER]
            )
            header.draw(surface)

        pygame.draw.line(
            surface,
            COLORS["text_muted"],
            (left + 40, th_y + 14),
            (self.card_rect.right - 30, th_y + 14),
            1
        )

        # Draw player rows
        y = th_y + 45

        if not self.players:
            text = t("no_players")
            width, height = self.font_row.size(text)

            no_players_text = TextRect(
                self.card_rect.centerx - width // 2,
                y - height // 2,
                width,
                height,
                text,
                pygame.Color(COLORS["text_muted"]),
                pygame.Color(0, 0, 0, 0),
                self.font_row,
                VERTICAL[CENTER],
                HORIZONTAL[CENTER]
            )
            no_players_text.draw(surface)

        else:
            rank = 1

            for score in self.players:

                if rank == 1:
                    color = COLORS["gold"]
                elif rank == 2:
                    color = COLORS["silver"]
                else:
                    color = COLORS["text_light"]

                row_data = [
                    (col_rank, str(rank), color),
                    (col_player, score.get("name", t("unknown_player")), COLORS["text_light"]),
                    (col_time, f"{score.get('best_time', 0):.2f} s", COLORS["text_light"])
                ]

                for x, text, text_color in row_data:
                    width, height = self.font_row.size(text)

                    row_text = TextRect(
                        x - width // 2,
                        y - height // 2,
                        width,
                        height,
                        text,
                        pygame.Color(text_color),
                        pygame.Color(0, 0, 0, 0),
                        self.font_row,
                        VERTICAL[CENTER],
                        HORIZONTAL[CENTER]
                    )
                    row_text.draw(surface)

                y += 40
                rank += 1

        # Draw return button
        self.btn_return.draw(surface)
        
    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.btn_return.collidepoint(event.pos):
                return "menu"
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            return "menu"
        return None
