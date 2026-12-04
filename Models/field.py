# Playing field (#5)
# Field class: draws the background and the 3 walls
# the ball bounces off (top, bottom, and the far side).
import pygame
from Shared.settings import FIELD_HORIZONTAL_WALL_COLOR, FIELD_VERTICAL_WALL_COLOR,FIELD_SINGLE_PLAYER_RIGHT_WALL_COLOR, FIELD_DIVIDER_COLOR, FIELD_SINGLE_PLAYER_RIGHT_WALL_THICKNESS

class GameField:
    """Represent the playing field, its boundaries and goal detection."""
    
    def __init__(self, x, y, width, height, wall_thickness = 20, is_single_player=False):
        """
        Initialize the playing field.

        Args:
             x (int): Horizontal position of the field.
             y (int): Vertical position of the field.
             width (int): Width of the playing field.
             height (int): Height of the playing field.
             wall_thickness (int): Thickness of the field boundaries.
        """
        
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.wall_thickness = wall_thickness
        self.rect = pygame.Rect(x, y, width, height)
        self.inner_rect = self.rect.inflate(-wall_thickness, -wall_thickness)
        self.is_single_player = is_single_player

    def draw(self, surface):
        """
        Draw the playing field boundaries and the middle divider.

        The top and bottom boundaries share one color, while the left
        and right boundaries share another color. The middle divider
        is drawn as evenly distributed dashes with equal lengths and gaps.

        Args:
             surface (pygame.Surface): The surface on which the playing field and its boundaries are drawn.

        Returns:
                None
        """
        
        #Left and Right boundaries
        pygame.draw.line(surface, FIELD_VERTICAL_WALL_COLOR, (self.rect.left, self.rect.top), (self.rect.left, self.rect.bottom), self.wall_thickness)
        #Right boundary
        if self.is_single_player:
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

    
    def check_goal(self, ball):
        
        """Return "left" or "right" if the ball crossed that border, else None."""
        if ball.x - ball.radius <= self.rect.left:
            return "left"
        
        if ball.x + ball.radius >= self.rect.right and not self.is_single_player:
            return "right"
        return None
    