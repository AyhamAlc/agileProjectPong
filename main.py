# Game launch (#8)
# Entry point: run this file to start the game.
# Contains the start menu loop with an option to start or exit.

import pygame
from Models.ball import ball
from Models.collision import Collision
from Models.paddle import Paddle
from Models.field import GameField
from Views.instruction import InstructionsScreen
from Models.menu import Menu, SelectModeScreen, SettingsScreen
from Shared.settings import WIDTH, HEIGHT, FPS, BG_COLOR, PADDLE_SIZES, PADDLE_SPEED, PADDLE_COLORS, PADDLE_COLOR, SERVE_KEYS, SERVE_INITIAL_SIDE, COLORS, TABLE_COLORS
from Models.game import LiveScoreBoard , speed_modifier, InputBox, run_name_screen
from Models.game_over import GameOverScreen
from Models.score_storage import ScoreStorage   
from Views.high_score import TwoPlayerLeaderboard, HighScoreModeSelection, SinglePlayerHighScore
from Views.hud import HUD
from Shared.translations import t
print(GameField.__module__)
print(GameField.__init__)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Pong")
clock = pygame.time.Clock()
game_ball = ball()
speed_control = speed_modifier()
game_field = GameField(0, 0, WIDTH, HEIGHT)
running = True
dt = 0       

#Objects with DEFAULT settings as inteded by the game, do not use: setup and copy for live game objects
DEFAULT_PADDLES = Paddle.init_x_mirrored_paddles(30, PADDLE_SIZES["m"], PADDLE_SPEED["medium"], 40, 40, True, (HEIGHT//2), PADDLE_COLOR)

#gameover state 
game_over_active = False #check if game is paused and game over screen is active
game_over_ui = None
last_goal_side = None #for resetting the ball after game over, to know which side scored last
serving_side = None if game_field.is_single_player else SERVE_INITIAL_SIDE

#HUD pause state
is_pause = False
hud = HUD(screen)

#Menu Design variables
menu_bg = COLORS['bg_color']



p1_score = 0
p2_score = 0
storage = ScoreStorage()
font =  pygame.font.Font(None,36)
return_menu = True

while return_menu:
    # start menu
    menu = Menu(0, 0, WIDTH, HEIGHT, menu_bg)
    choice = menu.run(screen)
    player_paddles = DEFAULT_PADDLES.copy()
    player_paddles = DEFAULT_PADDLES.copy()
    paddle_color = PADDLE_COLORS
    for paddle in player_paddles.values():
        paddle.color = PADDLE_COLORS[0]
    

    if choice == "quit":
        pygame.quit()
        raise SystemExit
    
    elif choice == "tutorial":
        menu.run_instructions(screen, menu_bg)
        continue

    elif choice == "high scores":
        # Open the screen for selecting a leaderboard mode
        selection = HighScoreModeSelection(screen)
        action = selection.run()
        
        if action == "two_player":

            # Open the Two Player leaderboard
            TwoPlayerLeaderboard(screen).run()

        elif action == "single_player":

            # Temporary until the Single Player leaderboard is connected
            SinglePlayerHighScore(screen).run(screen)
       
        continue
    elif choice == "play":
      mode = SelectModeScreen(screen, menu_bg).run(screen)
      if mode == "back":
          continue

      single = (mode == "single")
      game_field.is_single_player = single
      TARGET_SCORE = 1 if single else 8
      if single:
          player_paddles.pop("right")                   
    elif choice == "settings":
         SettingsScreen(screen, menu_bg).run(screen)
         continue
    clock.tick()

    if not game_field.is_single_player:
        name_boxes = [
        InputBox(300, 50, 490, 250, font, menu_bg, (255, 255, 255), text=t("player_1")),
        InputBox(300, 50, 490, 330, font, menu_bg, (255, 255, 255), text=t("player_2")),
        ]
        #p1_name, p2_name = run_name_screen(screen, clock, name_boxes, game_field.is_single_player)
    else:
        name_boxes = [
        InputBox(300, 50, 490, 250, font, menu_bg, (255, 255, 255), text=t("player_1")),
        ]

    p1_name, p2_name = run_name_screen(screen, clock, name_boxes, game_field.is_single_player)

    game_ball = ball()
    speed_control = speed_modifier()
    scoreboard = LiveScoreBoard(screen.get_width() // 2, 50, (0, 128, 255), (255, 80, 80), single_player=game_field.is_single_player,left_name=p1_name,right_name=p2_name)

    game_over_active = False
    game_over_ui = None
    last_goal_side = None
    serving_side = None if game_field.is_single_player else SERVE_INITIAL_SIDE
    is_pause = False
    p1_score = 0
    p2_score = 0
    running = True
    dt = 0
    show_popup = True  # Flag to control the display of the popup message
    popup = InstructionsScreen(screen, "single" if game_field.is_single_player else "double")
    clock.tick()

    while running:
    
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                return_menu = False

            if show_popup:
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and popup.button_return.collidepoint(event.pos):
                    show_popup = False 
                    clock.tick()  # Reset the clock to avoid a large dt after the popup
                continue  # Skip the rest of the event handling while the popup is shown    

            #listen to events from HUD
            hud_action = hud.handle_events(event)
            if hud_action == "pause" and not game_over_active:
                is_pause = not is_pause
            elif hud_action == "exit":
                running = False

            # Throw the ball in two-player mode when the serving player presses SPACE
            if (
                not game_field.is_single_player
                and event.type == pygame.KEYDOWN
                and serving_side
                and not game_over_active
                and not is_pause ):

                if event.key in SERVE_KEYS[serving_side]:
                    game_ball.throw_from_paddle(serving_side)
                    serving_side = None

            #if the game is over, handle the game over screen events
            if game_over_active and game_over_ui:
                action = game_over_ui.handle_events(event)
                if action == "replay":
                    game_over_active = False
                    game_over_ui = None
                    #when replaying, reset the ball to the last goal side so that the player who lost gets to serve
                    scoreboard.reset()
                    game_ball.reset(last_goal_side)
                    serving_side = None if game_field.is_single_player else SERVE_INITIAL_SIDE

                    #reset scores for two players mode
                    p1_score = 0
                    p2_score = 0
                    
                    for paddle in player_paddles.values():
                        paddle.reset()
                elif action == "menu":
                    running = False
                elif action == "quit":
                    running = False
                    return_menu = False
                    

        # If GAME over is not active, check for goals and update the game state and not pause
        if not show_popup and not game_over_active and not is_pause:
            #check if goal is scored, if so, set game_over_active to True and create a GameOverScreen instance
            goal_side = game_field.check_goal(game_ball)

            if goal_side is not None:
                scoreboard.add_point(goal_side)
                last_goal_side = goal_side
                #increment the scores for two players mode
                if goal_side == "left":
                    p2_score += 1
                else:
                    p1_score += 1
                #check the game ending condition
                if p1_score >= TARGET_SCORE or p2_score >= TARGET_SCORE:
                    game_over_active = True
                    if not game_field.is_single_player:
                        storage.save_scores(p1_name, p1_score, p2_name, p2_score)
                    else:
                        storage.save_time(p1_name, scoreboard.past_ms // 1000)
                    winner_name = p1_name if goal_side == "right" else p2_name
                    game_over_ui = GameOverScreen(screen, winner_name,game_field.is_single_player,scoreboard.past_ms)
                else:
                    game_ball.reset(goal_side)
                    serving_side = None if game_field.is_single_player else goal_side
            
            scoreboard.update(dt)

            """ball and paddle speed increment with time intervals"""
            awaiting_serve = not game_field.is_single_player and serving_side is not None
            increment = 0
            if not awaiting_serve:
                increment = speed_control.ball_speed_increment_with_time_intervals(dt)
            
            if increment > 0:
                game_ball.increase_speed(increment)
                for paddle in player_paddles.values():
                    paddle.increase_speed(increment)
            
            for paddle in player_paddles.values():
                paddle.update(pygame.key.get_pressed(), game_field.inner_rect)

            if not game_field.is_single_player and serving_side is not None:
                 # If it's two-player mode and a player is serving, update the ball's position to follow the serving paddle
                game_ball.update_on_paddle(player_paddles[serving_side], serving_side)
            else:
                game_ball.ball_movement()
                Collision.collision_detection(game_ball, player_paddles)
                Collision.wall_collision_detection(game_ball, game_field)
                Collision.third_wall_collision_detection(game_ball, game_field)

        screen.fill(TABLE_COLORS[0])
        game_field.draw(screen)
        game_ball.draw(screen)
        for paddle in player_paddles.values():
            paddle.draw(screen)

        scoreboard.draw(screen)
        #draw hud button on the right corner when is_pause is triggered
        hud.draw(is_paused=is_pause)
        #if game over is active, draw the game over screen on top of the game
        if show_popup:
            popup.draw()
        if game_over_active and game_over_ui:
            game_over_ui.draw()
            
        pygame.display.flip()
        dt = clock.tick(FPS)
        
    # Game ended (menu, quit, HUD exit, window closed)
    # Save single-player time when the game ends
    if game_field.is_single_player:
        storage.save_time(p1_name, scoreboard.past_ms // 1000)
        
pygame.quit()
