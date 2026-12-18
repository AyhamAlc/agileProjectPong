# Single-player mode (#7)
# Game class: main game loop (handle input, update, draw).
# Creates the field, ball and paddle and connects them.
import pygame
from Shared.settings import (BALL_SPEED_INCREMENT, INTERVAL_S, PADDLE_SPEED_INCREMENT, COLORS,
                             HORIZONTAL_ALIGNMENT as HORIZONTAL,
                             VERTICAL_ALIGNMENT as VERTICAL,
                             CENTER_ALIGNMENT as CENTER)
from Models.textrect import TextRect
from Shared.translations import t, get_font

window_bg = COLORS['bg_color']
border_color = COLORS['mint']

class LiveScoreBoard:
    """
    Scoreboard of current game.
    
    Points on 2 player mode, timer on 1 player mode
    """
    def __init__(
            self, 
            x:int, 
            y:int, 
            left_color:pygame.Color, 
            right_color:pygame.Color, 
            font_size:int=72, 
            single_player:bool=False,
            left_name:str|None=None, 
            right_name:str|None=None
            ) -> None:
        
        """
        Initialize the live scoreboard

        Args:
            x(int): horizontal position of the scoreboard
            y(int): vertical position of the scoreboard
            left_color(pygame.Color): Color used for the left score and name.
            right_color(pygame.Color): Color used for the right score and name.
            font_size(int): Score and timer font size, default = 72
            single_player(bool): displays score or timer for 2 or 1 player respectively, defualt=False
            left_name(str): Name displayed on the left, default t("player_1")
            right_name(str): Name displayed on the right, default t("player_2")
        """

        self.left = 0
        self.right = 0
        self.left_name = left_name or t("player_1")
        self.right_name = right_name or t("player_2")
        self.x = x
        self.y = y
        self.left_color = pygame.Color(left_color)
        self.right_color = pygame.Color(right_color)
        self.font = pygame.font.Font(None,font_size)
        self.name_font = pygame.font.Font(None, 32)
        self.past_ms = 0
        self.single_player = single_player

    def update(self, dt:int) -> None:
        """
        Update elapsed time in single player mode

        Args:
            dt(int): elapsed time to add, in milliseconds
        """
        if self.single_player == True:
            self.past_ms += dt
        

    def add_point (self, goal_side:str) -> None:
        """
        Award point to the side that scored

        Args:
            goal_side(str): the side on which goal was scored - the oposite side is the side that scored ("left" or "right")
        """
        if self.single_player == True:
            return
        if goal_side == "left":
            self.right += 1
        elif goal_side == "right":
            self.left += 1

    def reset(self) -> None:
        """
        Reset scoreboard for new game.
        """
        self.left = 0
        self.right = 0
        self.past_ms = 0


    def draw_score(self,screen:pygame.Surface) -> None:
        """
        Draw score per player on given pygame.Surface

        Args:
            screen(pygame.Surface): The surface on which to draw the the score.
        """
        left_score = TextRect(
            self.x - 200, self.y - 40, 200, 80,
            str(self.left), self.left_color, pygame.Color(0, 0, 0, 0),
            self.font, VERTICAL[CENTER], HORIZONTAL[CENTER]
        )

        right_score = TextRect(
            self.x, self.y - 40, 200, 80,
            str(self.right), self.right_color, pygame.Color(0, 0, 0, 0),
            self.font, VERTICAL[CENTER], HORIZONTAL[CENTER]
        )

        left_name = TextRect(
            self.x - 200, self.y + 25, 200, 40,
            self.left_name, self.left_color, pygame.Color(0, 0, 0, 0),
            get_font(32), VERTICAL[CENTER], HORIZONTAL[CENTER]
        )

        right_name = TextRect(
            self.x, self.y + 25, 200, 40,
            self.right_name, self.right_color, pygame.Color(0, 0, 0, 0),
            get_font(32), VERTICAL[CENTER], HORIZONTAL[CENTER]
        )

        left_score.draw(screen)
        right_score.draw(screen)
        left_name.draw(screen)
        right_name.draw(screen)

    def draw_time(self,screen: pygame.Surface) -> None:
        """
        Draw elapsed time on given pygame.Surface
        
        Args:
            screen(pygame.Surface): The surface on which to draw the timer
        """
        seconds = self.past_ms // 1000
        time_str = (f"{seconds // 60:02}:{seconds % 60:02}")

        timer_rect = TextRect(
            self.x - 100, self.y - 40, 200, 80,
            time_str, self.left_color, pygame.Color(0, 0, 0, 0),
            self.font, VERTICAL[CENTER], HORIZONTAL[CENTER]
        )

        timer_rect.draw(screen)


    def draw(self,screen:pygame.Surface) -> None:
        """
        Draw self on a Pygame surface

        Draws score on 2 player mode, or timer on 1 player mode

        Args:
            surface(pygame.Surface): The surface on which to draw self.
        """   
        if self.single_player:
            self.draw_time(screen)
        else:
            self.draw_score(screen)

class speed_modifier:
    """
    Manage speed increments for the ball and paddle over time.
    Attributes:
        past_ms(int): Accumulated time in milliseconds since the last speed increment, initial = 0
    """
    def __init__(self) -> None:
        """Initialize the speed modifier with default value"""
        self.past_ms = 0

    def ball_speed_increment_with_time_intervals(self, dt: int) -> int:
        """
        Calculate the ball's speed based on elapsed time.

        Args:
            dt(int): Elapsed time to add, in milliseconds
        
        Returns:
            increment(int): the configured ball speed increment, or 0
        """
        self.past_ms += dt

        if self.past_ms >= INTERVAL_S * 1000:
            self.past_ms -= INTERVAL_S * 1000
            return BALL_SPEED_INCREMENT

        return 0
    
    def paddle_speed_increment_with_time_intervals(self, dt:int) -> int:
        """
        Calculate the paddle's speed based on elapsed time.
        
        Args:
            dt(int): elapsed time to add, in milliseconds
        
        Returns:
            increment(int): the configured paddle speed increment, or 0
        """
        self.past_ms += dt

        if self.past_ms >= INTERVAL_S * 1000:
            self.past_ms -= INTERVAL_S * 1000
            return PADDLE_SPEED_INCREMENT

        return 0

class InputBox:
    "Text area that takes user input"
    def __init__(
            self, 
            width:int, 
            height:int, 
            left:int, 
            top:int, 
            font:pygame.font.Font, 
            bg_color:pygame.Color, 
            txt_color:pygame.Color,
            text:str="", 
            max_length:int=12
            ) -> None:

        """
        Initialize input box

        Args::
            width(int): Width of the box.
            height(int): Height of the box.
            left(int): Left position of the box.
            top(int): Top position of the box.
            font(pygame.font.Font): Font used to display the text.
            bg_color(pygame.Color): Background color.
            txt_color(pygame.Color): Text color.
            text(str): Initial text, default ""
            max_length(int): Maximum number of characters allowed, default 12

        """


        self.rect = pygame.Rect(left, top, width, height)
        self.font = font
        self.bg_color = pygame.Color(bg_color)
        self.txt_color = pygame.Color(txt_color)
        self.text = text
        self.max_length = max_length
        self.active = False

    def handle_event(self, event:pygame.Event) -> None:
        """
        Update input box based on event

        Args:
            event(pygame.Event): the event to handle
        """
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            self.active = self.rect.collidepoint(event.pos)
        elif event.type == pygame.KEYDOWN and self.active:
            if event.key == pygame.K_BACKSPACE:
                self.text = self.text[:-1]
            elif event.key == pygame.K_RETURN:
                self.active = False
            elif len(self.text) < self.max_length and event.unicode.isprintable():
                self.text += event.unicode

    def draw(self, surface:pygame.Surface) -> None: 
        """Draw the input box on the given surface.
        Args:
            surface(pygame.surface): The Pygame surface to draw the input box on.
        """
        pygame.draw.rect(surface, self.bg_color, self.rect)
        border = border_color if self.active else (120, 120, 120)
        pygame.draw.rect(surface, border, self.rect, 2, border_radius=10)

        text_rect = TextRect(
            self.rect.left, self.rect.top, self.rect.width, self.rect.height,
            self.text, self.txt_color, pygame.Color(0, 0, 0, 0),
            self.font, VERTICAL[CENTER], HORIZONTAL[CENTER]
        )

        text_rect.draw(surface)
        
def run_name_screen(screen:pygame.Surface, clock: pygame.time.Clock, boxes:list[InputBox], is_single_player:bool=False) -> tuple[str, str]:
    """
    Show the name-entry screen for input, return player name(s)

    Args:
        screen: The surface to draw on.
        clock: The clock of current game
        boxes: The input boxes for the player names.
        is_single_player: determines if 1 or 2 input boxes should render, default = False

    Returns:
        player_names(tuple[str, str]): The two player-name strings; the second is empty in single-player mode.
    """
    title_font = pygame.font.Font(None, 48)
    #title = title_font.render(t("enter_names"), True, (255, 255, 255)) - not used anymore
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit
            if event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                if is_single_player:
                    return boxes[0].text or t("player_1"), ""#Return empty string for player 2 name
                return boxes[0].text or t("player_1"), boxes[1].text or t("player_2")
            for box in boxes:
                box.handle_event(event)
        screen.fill(window_bg)

        title_rect = TextRect(
            screen.get_width() // 2 - 250, 120, 500, 60,
            t("enter_names"), pygame.Color(255, 255, 255),
            pygame.Color(0, 0, 0, 0), get_font(48),
            VERTICAL[CENTER], HORIZONTAL[CENTER]
        )

        title_rect.draw(screen)

        for box in boxes:
            box.draw(screen)
        pygame.display.flip()
        clock.tick(60)