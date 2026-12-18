import pygame
import random

from Shared.settings import FPS, SERVE_KEYS, TABLE_COLORS, WIDTH, HEIGHT, COLORS, PADDLE_SIZES, PADDLE_SPEED, PADDLE_COLORS, SERVE_INITIAL_SIDE, QUESTION_MILESTONES

from Shared.translations import t
from Views.hud import HUD
from Views.high_score import HighScoreModeSelection, TwoPlayerLeaderboard, SinglePlayerHighScore
from Views.instruction import InstructionsScreen
from Models.collision import Collision
from Models.game_over import GameOverScreen
from Models.score_storage import ScoreStorage
from Models.field import GameField
from Models.paddle import Paddle
from Models.ball import ball as Ball
from Models.menu import Menu, SelectModeScreen, SettingsScreen
from Models.game import InputBox, run_name_screen, speed_modifier, LiveScoreBoard
from Models.power_ups import PowerUpSpawner, random_power_up, spawn_power_up
from Models.rally import Rally
from Models.questions import get_random_question, get_multiplayer_question
from Models.power_ups import PowerUpSpawner, random_power_up, spawn_power_up
from Shared.sfx import SFX

class GameState:
    """
    The programs main component

    Owns the games shared state, game objects, menus, and gameplay services
    """
    def __init__(self) -> None:
        """
        Initializes the GameState
        """
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Pong")
        self.clock = pygame.time.Clock()

        self.hud = HUD(self.screen)
        self.storage = ScoreStorage()
        self.font = pygame.font.Font(None, 36)
        self.menu_bg = COLORS["bg_color"]
        self.SFX = SFX()
        self.SFX.play_bgm()

        self.game_field = GameField(0, 0, WIDTH, HEIGHT)

        self.is_single_player = False
        self.return_to_menu = True
        self.running = True
        self.is_paused = False
        self.game_over_active = False
        self.show_popup = False

        # POWER-UP ATTRIBUTES
        self.power_up_spawner = PowerUpSpawner()
        self.active_power_ups = []
        self.current_effect = None


        #PLACEHOLDER ATTRIBUTES
        #The attributes bellow are presented with values that are replaced during runtime
        #They are presented here to give a better overview of all class attributes
        self.player_names = {"left": t("player_1"), "right": t("player_2")}
        self.game_over_ui = None
        self.target_score = 0
        self.speed_control = None
        self.game_paddles = {"left": None, "right": None}
        self.game_ball = None
        self.popup = None
        self.scores = {"left": 0, "right": 0}
        self.dt = 0
        self.serving_side= None
        self.scoreboard = None
        self.rally = Rally(screen=self.screen)
        self.last_question = None
        self.question_active = False
        self.last_multiplayer_question = None
        self.triggered_milestones = set()

    def run(self) -> None:
        """
        The games entry point

        Runs the main menu loop and shuts down on exit
        """
        try:
            while self.return_to_menu:
                self.run_menu()
        finally:
            pygame.quit()

    def run_menu(self) -> None:
        """
        Display the main menu and calls next function depending on selected option

        Implemented options "quit", "play", "high scores", "tutorial", "settings"
        """
        menu = Menu(0, 0, WIDTH, HEIGHT, self.menu_bg)
        choice = menu.run(self.screen)

        if choice == "quit":
            self.return_to_menu = False
        elif choice == "play":
            self.start_game()
        elif choice == "high scores":
            self.run_high_scores()
        elif choice == "tutorial":
            menu.run_instructions(self.screen, self.menu_bg)
        elif choice == "settings":
            SettingsScreen(self.screen, self.menu_bg).run(self.screen)

    def start_game(self) -> None:
        """
        Sets up and starts the main gameplay loop

        Select a game mode, 
        initializes the match with fresh game objects,
        runs the game loop, 
        and stores single player match time when game loop exits
        """
        mode = SelectModeScreen(self.screen, self.menu_bg).run(self.screen)
        if mode == "back":
            return

        self.is_single_player = mode == "single"

        self.set_player_names()
        self.reset_game()

        self.target_score = 1 if self.is_single_player else 8

        for paddle in self.game_paddles.values():
            paddle.color = PADDLE_COLORS[0]

        if self.is_single_player:
            self.game_paddles.pop("right", None)

        self.popup = InstructionsScreen(
            self.screen,
            "single" if self.is_single_player else "double",
        )
        self.show_popup = True
        self.running = True

        while self.running:
            self.event_listener()
            self.update()
            self.draw()

        if self.is_single_player:
            self.storage.save_time(
                self.player_names["left"],
                self.scoreboard.past_ms // 1000,
            )

    def reset_game(self) -> None:
        """
        Creates fresh game objects and updates game settings

        Creates:
            paddles, ball, scoreboard, and speed controller
        Resets:
            2P question state and triggered score milestones
        
        Setup dependant on selected game mode (1 player or 2 player)
        """
        self.speed_control = speed_modifier()
        self.game_paddles = Paddle.init_x_mirrored_paddles(
            30,
            PADDLE_SIZES["m"],
            PADDLE_SPEED["medium"],
            40,
            40,
            True,
            HEIGHT // 2,
            PADDLE_COLORS[0]
        )
        if self.is_single_player:
            self.game_paddles.pop("right")

        self.game_ball = Ball()
        self.active_power_ups.clear()
        self.current_effect = None

        self.game_over_active = False
        self.game_over_ui = None
        self.is_paused = False
        self.scores = {"left": 0, "right": 0}
        self.dt = 0
        self.question_active = False 
        self.last_multiplayer_question = None
        self.triggered_milestones.clear()
        self.hud.hide_question()
        self.serving_side = (
            None
            if self.is_single_player
            else SERVE_INITIAL_SIDE
        )

        self.scoreboard = LiveScoreBoard(
            self.screen.get_width() // 2,
            50,
            (0, 128, 255),
            (225, 80, 80),
            single_player=self.is_single_player,
            left_name=self.player_names["left"],
            right_name=self.player_names["right"],
        )

        self.clock.tick()
        self.rally.new_match()

    def run_high_scores(self) -> None:
        """
        Show the leaderboard based on selected mode
        """
        selection = HighScoreModeSelection(self.screen)
        mode = selection.run()

        if mode == "two_player":
            TwoPlayerLeaderboard(self.screen).run()
        elif mode == "single_player":
            SinglePlayerHighScore(self.screen).run(self.screen)

    def set_player_names(self) -> None:
        """
        Collect player names from input

        Generates InputBoxes for name input, one or two depending on game mode.

        Keys are "left" and "right" to match other game dictionaries
        """
        name_boxes = [InputBox(300, 50, 490, 250, self.font, self.menu_bg, (255, 255, 255), text=t("player_1"))]
        if not self.is_single_player:
            name_boxes.append(
                InputBox(300, 50, 490, 330, self.font, self.menu_bg, (255, 255, 255), text=t("player_2"))
            )

        p1_name, p2_name = run_name_screen(self.screen, self.clock, name_boxes, self.is_single_player)
        self.player_names["left"] = p1_name
        self.player_names["right"] = p2_name 

    def event_listener(self) -> None:
        """
        Logic for listening to events during main gameplay loop

        Implemented events for instruction-popup, HUD, serve, and game-over events

        Updates program and game loop sentinels on QUIT event to continue through -> start_game() -> run()
        """
        for event in pygame.event.get():
            if event.type == pygame.QUIT: #Program and game loop sentinels gets set to false
                self.running = False
                self.return_to_menu = False
                continue    # Step 1: Continues in game loop in start_game(), sentinel == False -> Step 2
                            # Step 2: Continues in program loop in run(), sentinel == False, program exit

            if self.show_popup:
                if (
                    event.type == pygame.MOUSEBUTTONDOWN
                    and event.button == 1
                    and self.popup.button_return.collidepoint(event.pos)
                ):
                    self.SFX.play_click()
                    self.show_popup = False
                    self.clock.tick()
                continue #Continues in game loop in start_game()

            if self.question_active:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_n:
                        self.last_multiplayer_question = get_multiplayer_question(
                            self.last_multiplayer_question)
                        self.hud.show_question(self.last_multiplayer_question)
                        
                    elif event.key == pygame.K_RETURN:
                        self.question_active = False
                        self.hud.hide_question()

                continue
            
            hud_action = self.hud.handle_events(event)
            if hud_action == "pause" and not self.game_over_active:
                self.is_paused = not self.is_paused
                self.SFX.pause_bgm() if self.is_paused else self.SFX.unpause_bgm()
            elif hud_action == "exit":
                self.running = False
                self.SFX.unpause_bgm()
                continue #Continues in game loop in start_game()

            self.handle_serve_event(event)
            self.handle_game_over_event(event)

    def handle_serve_event(self, event:pygame.Event) -> None:
        """
        When a serving_side is set, launches the ball from the paddle of that side when valid serve key is pressed

        Args:
            event(pygame.Event): the event to check, expects pygame.KEYDOWN event
        """
        if (
            not self.is_single_player
            and self.serving_side is not None
            and not self.game_over_active
            and not self.is_paused
            and event.type == pygame.KEYDOWN
            and event.key in SERVE_KEYS[self.serving_side]
        ):
            self.game_ball.throw_from_paddle(self.serving_side)
            self.serving_side = None
            self.hud.hide_notification() # Hide serve notification once the ball is served

    def handle_game_over_event(self, event:pygame.Event) -> None:
        """
        On game-over event, presents options window

        Implemented options: "replay", "menu", "quit"

        Args:
            event(pygame.Event): the event to check, expects game-over event
        """
        if not self.game_over_active or self.game_over_ui is None:
            return

        action = self.game_over_ui.handle_events(event)

        if action == "replay":
            self.SFX.unpause_bgm()
            self.reset_game()
            if not self.is_single_player:
                self.serving_side = random.choice(["left", "right"]) #In case we want to hold the ball oscillating
                self.hud.show_notification(t("spacebar_serve")) #prompt before replaying
        elif action == "menu":
            self.SFX.unpause_bgm()
            self.running = False
        elif action == "quit":
            self.running = False
            self.return_to_menu = False
            
    def handle_goal(self, goal_side: str) -> None:
        """
        Update score and handle the results on a goal
        A goal on one side updates the score on the other side, 
        ex: a goal on left means that right scored

        If target score has not been reached: resets the ball and sets the next serving side

        If target score has been reached: ends the match
        
        Args:
            goal_side(str): the side where the Ball passed the goal line, "left" or "right"
        """
        
        if self.current_effect is not None:
            self.current_effect.deactivate()
            self.current_effect = None
        scoring_side = "right" if goal_side == "left" else "left" #A goal on left side means right player scored
        self.rally.reset() #Reset rally count on goal
        self.scores[scoring_side] += 1
        self.scoreboard.add_point(goal_side)

        if max(self.scores.values()) >= self.target_score:
            self.game_over_active = True
            self.SFX.pause_bgm()
            self.SFX.game_over(self.is_single_player)

            if self.is_single_player:
                self.storage.save_time(
                    self.player_names["left"],
                    self.scoreboard.past_ms // 1000,
                )
            else:
                self.storage.save_scores(
                    self.player_names["left"],
                    self.scores["left"],
                    self.player_names["right"],
                    self.scores["right"],
                )
            question = get_random_question(self.last_question)
            self.last_question = question
            self.game_over_ui = GameOverScreen(
                self.screen,
                self.player_names[scoring_side],
                self.is_single_player,
                self.scoreboard.past_ms,
                names=self.player_names,
                score=self.scores,
                best_rally=self.rally.best,
                question=question
            )
        else:
            self.SFX.play_goal()
            self.game_ball.reset(goal_side)
            self.serving_side = (
                None
                if self.is_single_player
                else goal_side
            )
            # Notification - Serve promopt
            if not self.is_single_player and sum(self.scores.values()) == 1:
                self.hud.show_notification(t("spacebar_serve"))
<<<<<<< GameState.py
=======
            # Show icebreaker question at score milestones
            score = self.scores[scoring_side]
            if (not self.is_single_player
                and score in QUESTION_MILESTONES
                and score not in self.triggered_milestones):
                self.triggered_milestones.add(score)
                self.last_multiplayer_question = get_multiplayer_question(self.last_multiplayer_question)
                self.question_active = True
                self.hud.show_question(self.last_multiplayer_question)
>>>>>>> GameState.py

    def update(self) -> None:
        """
        Advance the match by one frame during active gameplay.

        Checks for goals, updates the scoreboard and speed, moves paddles and ball, 
        and checks for collisions.
        
        Does nothing while the instructions popup, pause state, icebreaker questions or game-over screen is active.
        """
        if self.show_popup or self.game_over_active or self.is_paused or self.question_active:
            return

        goal_side = self.game_field.check_goal(self.game_ball, self.is_single_player)
        if goal_side is not None:
            self.handle_goal(goal_side)

        if self.game_over_active or self.question_active:
            return

        self.scoreboard.update(self.dt)

        awaiting_serve = (
            not self.is_single_player
            and self.serving_side is not None
        )
        increment = 0
        if not awaiting_serve:
            increment = self.speed_control.ball_speed_increment_with_time_intervals(
                self.dt
            )

        if increment > 0:
            self.game_ball.increase_speed(increment)
            for paddle in self.game_paddles.values():
                paddle.increase_speed(increment)

        for paddle in self.game_paddles.values():
            paddle.update(
                pygame.key.get_pressed(),
                self.game_field.inner_rect,
            )

        if not self.is_single_player and self.serving_side is not None:
            self.game_ball.update_on_paddle(
                self.game_paddles[self.serving_side],
                self.serving_side,
            )
        else:
            self.game_ball.ball_movement()
            hit_side = Collision.collision_detection(self.game_ball, self.game_paddles)
            if hit_side is not None:
                self.rally.hit()
                if self.current_effect is not None:
                    self.current_effect.on_paddle_hit(hit_side)
            Collision.wall_collision_detection(self.game_ball, self.game_field)
            Collision.third_wall_collision_detection(
                self.game_ball,
                self.game_field,
                self.is_single_player
            )

        if not self.is_single_player:
            # Track and update power-ups only in two-player mode
            if self.power_up_spawner.update(self.dt, len(self.active_power_ups)):
                spawn_power_up(
                    random_power_up(),
                    self.game_field.inner_rect,
                    self.active_power_ups,
                )
            for item in self.active_power_ups[:]:
                hitter = Collision.gadget_collision_detection(self.game_ball, item.rect)
                if hitter is not None:
                    self.active_power_ups.remove(item)
                    if item.targets_opponent:
                        side = "right" if hitter == "player1" else "left"
                    else:
                        side = "left" if hitter == "player1" else "right"
                    if self.current_effect is not None:
                        self.current_effect.deactivate()  # end the old one first
                    item.activate(self.game_paddles, self.game_ball, side)
                    self.current_effect = item

            if self.current_effect is not None:
                self.current_effect.update(self.dt)  # shrinks the paddle back when time is up
                if not self.current_effect.active:
                    self.current_effect = None

    def draw(self) -> None:
        """
        Draw current frame and update elapsed time
        """
        self.screen.fill(TABLE_COLORS[0])
        self.game_field.draw(self.screen, self.is_single_player)
        self.game_ball.draw(self.screen)

        for paddle in self.game_paddles.values():
            paddle.draw(self.screen)

        for power_up in self.active_power_ups:
            self.screen.blit(power_up.image, power_up.rect)

        self.scoreboard.draw(self.screen)
        self.hud.draw(self.is_paused)
        if not self.is_single_player:
            self.rally.draw(self.screen)

        if self.show_popup:
            self.popup.draw()
        if self.game_over_active and self.game_over_ui is not None:
            self.game_over_ui.draw()

        pygame.display.flip()
        self.dt = self.clock.tick(FPS)