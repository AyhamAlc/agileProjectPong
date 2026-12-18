# Shared constants used by all files:
# screen size, colours, FPS, paddle/ball sizes and speeds.
import pygame
import pygame.color

WIDTH = 1280
HEIGHT =  720
FPS = 60
BG_COLOR = "black"
QUESTION_MILESTONES = (3, 5, 7) # when icebreaker ques are asked.

"""ball properties"""

X_CORD_CIRCLE = 640
Y_CORD_CIRCLE = 360
RADIUS = 12
BALL_COLOR = (255, 0 , 0)

"""ball and paddle speed properties"""
BALL_INITIAL_SPEED = 7
INTERVAL_S = 1  # Time interval in seconds for speed increment
BALL_SPEED_INCREMENT = .3
PADDLE_SPEED_INCREMENT = 1
BALL_MAX_SPEED = 25
PADDLE_MAX_SPEED = 13

"""sound settings"""
# Path to sound files
BGM_PATH = "Data/sounds/BGM.mp3"
CLICK_SFX_PATH = "Data/sounds/click.wav"
PADDLE_HIT_SFX_PATH = "Data/sounds/Paddle.mp3"
WALL_HIT_SFX_PATH = "Data/sounds/wall hit.wav"
GOAL_SFX_PATH = "Data/sounds/goal.wav"
SINGLE_PLAYER_END_SFX_PATH = "Data/sounds/game_over.wav"
TWO_PLAYER_END_SFX_PATH = "Data/sounds/game_over.wav"
BGM_VOLUME = 0.4    # Volume level for background music
SFX_VOLUME = 0.7    #  Volume level for sound effects 

"""Dictionary of all colors provided by pygame Color"""
"""Key is the Name entry on this table: https://www.pygame.org/docs/ref/color_list.html"""
COLORS = {
    name: pygame.Color(value)
    for name, value in pygame.color.THECOLORS.items()
}

"""Paddle properties"""
PADDLE_COLOR = COLORS["white"]
PADDLE_SIZES = {"l": HEIGHT // 2, "m": HEIGHT // 4, "s": HEIGHT // 6}
PADDLE_SPEED = {"fast": 20, "medium": 10, "slow": 5}

"""Serve settings"""
SERVE_INITIAL_SIDE = None       # Initial serving side at match start ("left", "right", or None)
SERVE_INITIAL_OFFSET = 0.0      # Initial normalized position along paddle (-1.0 = top, 0.0 = center, 1.0 = bottom)
SERVE_INITIAL_SLIDE_DIR = 1     # Initial slide direction (1 = down, -1 = up)
SERVE_SLIDE_SPEED = 0.04        # Speed at which the ball oscillates along the paddle
SERVE_MAX_ANGLE = 55.0          # Max launch angle in degrees at the paddle tips
SERVE_KEYS = { "left": (pygame.K_SPACE,), "right": (pygame.K_SPACE,),}

# colors used in the game_over button and the start menu button are not included in this dictionary
#Surface & Background 
COLORS.update({
    "bg_color": pygame.Color("#0B1020"), #window background color
    "card_bg": pygame.Color("#131C2F"), #dialog card background color
    "card_border": pygame.Color("#26344E"), #dialog card border color
    # primary action
    "mint": pygame.Color("#5EF2D0"), 
    "mint_hover": pygame.Color("#7DF8DE"),
    # secondary action
    "btc_sec": pygame.Color("#1D2A44"),#muted button (main menu, quit)
    "btc_hover": pygame.Color("#293A5C"), #secondary button hover state
    "btc_border": pygame.Color("#2D3E5F"), #secondary button border color
    # text colors
    "text_light": pygame.Color("#F5F7FF"), #primary text color with high contrast
    "text_dark": pygame.Color("#0B1020"), #contrast text color for bright buttons
    "text_muted": pygame.Color("#A1AEC7"), #muted text color for subtitles and prompt text
    #player 2
    "player2": pygame.Color("#9D8CFF"), #Soft lilac for P2 paddle & badges
})

#Field boundary colors
FIELD_HORIZONTAL_WALL_COLOR = pygame.Color("#5EF2D0")
FIELD_VERTICAL_WALL_COLOR = pygame.Color("#2D3E5F")
FIELD_SINGLE_PLAYER_RIGHT_WALL_COLOR = pygame.Color("#167D06")
FIELD_DIVIDER_COLOR = pygame.Color("#A1AEC7")

#Field boundary proparties
FIELD_SINGLE_PLAYER_RIGHT_WALL_THICKNESS = 40


"""TextRect styling constants"""
LEFT_ALIGNMENT = "left"
CENTER_ALIGNMENT = "center"
RIGHT_ALIGNMENT = "right"
TOP_ALIGNMENT = "top"
BOTTOM_ALIGNMENT = "bottom"
HORIZONTAL_ALIGNMENT = {LEFT_ALIGNMENT: LEFT_ALIGNMENT, CENTER_ALIGNMENT: CENTER_ALIGNMENT, RIGHT_ALIGNMENT: RIGHT_ALIGNMENT}
VERTICAL_ALIGNMENT = {TOP_ALIGNMENT: TOP_ALIGNMENT, CENTER_ALIGNMENT: CENTER_ALIGNMENT, BOTTOM_ALIGNMENT: BOTTOM_ALIGNMENT}

#Settings color variables
BALL_COLORS   = [BALL_COLOR, (106,13,173), (80,200,120), (80,160,255), (255,210,60)]
PADDLE_COLORS = [PADDLE_COLOR, (255,80,80), (80,200,120), (80,160,255), (255,210,60)]
TABLE_COLORS  = [BG_COLOR, (30,60,40), (193,143,50), (70,30,30)]
