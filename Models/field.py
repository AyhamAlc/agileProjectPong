# Playing field (#5)
# Field class: draws the background and the 3 walls
# the ball bounces off (top, bottom, and the far side).
import pygame
from Shared.settings import FIELD_HORIZONTAL_WALL_COLOR, FIELD_VERTICAL_WALL_COLOR,FIELD_SINGLE_PLAYER_RIGHT_WALL_COLOR, FIELD_DIVIDER_COLOR, FIELD_SINGLE_PLAYER_RIGHT_WALL_THICKNESS
from Models.ball import ball

class GameField:
    """
    Represent the playing field, its boundaries and goal detection.
    """
    
    def __init__(self, x: int, y: int, width: int, height:int, wall_thickness:int = 20, is_single_player:bool = False) -> None:
        """
        Initialize the playing field

        Args:
             x(int): Horizontal position of the field.
             y(int): Vertical position of the field.
             width(int): Width of the playing field.
             height(int): Height of the playing field.
             wall_thickness(int): Thickness of the field boundaries, default = 20

        """
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.wall_thickness = wall_thickness
        self.rect = pygame.Rect(x, y, width, height)
        self.inner_rect = self.rect.inflate(-wall_thickness, -wall_thickness)

    def draw(self, surface: pygame.Surface, is_single_player: bool) -> None:
        """
        Draw self on a Pygame surface.

        Args:
            surface(pygame.Surface): The surface on which to draw the game field.
            is_single_player(bool): the boolean held by GameState
        """        
        #Left and Right boundaries
        pygame.draw.line(surface, FIELD_VERTICAL_WALL_COLOR, (self.rect.left, self.rect.top), (self.rect.left, self.rect.bottom), self.wall_thickness)
        #Right boundary
        if is_single_player:
            right_wall_color = FIELD_SINGLE_PLAYER_RIGHT_WALL_COLOR
            right_wall_thickness = FIELD_SINGLE_PLAYER_RIGHT_WALL_THICKNESS
        else:
            right_wall_color = FIELD_VERTICAL_WALL_COLOR
            right_wall_thickness = self.wall_thickness
        pygame.draw.line(surface, right_wall_color, (self.rect.right, self.rect.top), (self.rect.right, self.rect.bottom), right_wall_thickness)
        
        #Top and Bottom boundaries
        pygame.draw.line(surface, FIELD_HORIZONTAL_WALL_COLOR, (self.rect.left, self.rect.top), (self.rect.right, self.rect.top), self.wall_thickness)
        pygame.draw.line(surface, FIELD_HORIZONTAL_WALL_COLOR, (self.rect.left, self.rect.bottom), (self.rect.right, self.rect.bottom), self.wall_thickness)
        
        #Dahsed Middle Divider
        dash_count = 10
        gap_length = 30
        x = self.rect.centerx
        
        start_y = self.rect.top + self.wall_thickness // 2
        end_y = self.rect.bottom - self.wall_thickness // 2
        
        available_height = end_y - start_y
        dash_length = (available_height - (dash_count - 1) * gap_length) / dash_count
        
        for i in range(dash_count):
            y_start = round(start_y + i * (dash_length + gap_length))
            y_end = round(y_start + dash_length)
            pygame.draw.line(surface, FIELD_DIVIDER_COLOR, (x, y_start), (x, y_end), 2)

    
    def check_goal(self, ball: ball, is_single_player: bool) -> str | None:        
        """
        Checks for goal side
        
        Args:
            ball(ball): the game ball of current game
            is_single_player(bool): the boolean held by GameState
        
        Returns:
            Goal side (str | None): "left", "right", or None
        """
        if ball.x - ball.radius <= self.rect.left:
            return "left"
        
        if ball.x + ball.radius >= self.rect.right and not is_single_player:
            return "right"
        return None
    