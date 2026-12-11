import pygame
import math
import random
from Shared.settings import X_CORD_CIRCLE, Y_CORD_CIRCLE, RADIUS, BALL_COLORS, BALL_INITIAL_SPEED, BALL_MAX_SPEED, SERVE_INITIAL_OFFSET, SERVE_INITIAL_SLIDE_DIR, SERVE_SLIDE_SPEED, SERVE_MAX_ANGLE
from Models.paddle import Paddle

class ball:
    """
    Represents the game ball, its movement, and its serve state.
    """
    def __init__(self) -> None:
        """
        Initialize the ball's position, speed, direction, appearance, and serve state.

        A default ball's initial direction is chosen randomly toward either side of the play area.
        """
        self.x = float(X_CORD_CIRCLE)
        self.y = float(Y_CORD_CIRCLE)
        self.radius = RADIUS
        self.color = BALL_COLORS[0]
        self.initial_speed = BALL_INITIAL_SPEED
        self.current_speed = BALL_INITIAL_SPEED
        self.max_speed = BALL_MAX_SPEED
        self.direction = random.choice([random.uniform(-35, 35), random.uniform(145, 215)]) # Random initial direction
        self.serve_offset = SERVE_INITIAL_OFFSET
        self.serve_slide_dir = SERVE_INITIAL_SLIDE_DIR
        self.serve_slide_speed = SERVE_SLIDE_SPEED

    def draw(self, surface: pygame.Surface) -> None:
        """
        Draw self on given surface.

        Args:
            surface(pygame.Surface): The surface on which to draw the ball.
        """        
        pygame.draw.circle(surface, self.color, (self.x, self.y), self.radius)


    def ball_movement(self) -> None:
        """
        Move the ball at its configured speed in the current direction.
        """
        rad = math.radians(self.direction)

        self.x += self.current_speed * math.cos(rad)
        self.y += self.current_speed * math.sin(rad)

    def choose_ball_direction(self, goal_side: str | None) -> float:
        """
        Choose direction to serve after a goal.

        Args:
            goal_side(str): The side that scored the goal ("left", "right" or None)
        Returns:
            new direction(float): The new direction angle in degrees
        """
        if goal_side is None:
            return random.choice([random.uniform(-35, 35), random.uniform(145, 215)])
        else:
            if goal_side == "left":
                return random.uniform(145, 215)
            else:
                return random.uniform(-35, 35)  

    def increase_speed(self, increment: int) -> None:
        """
        Increase speed, caped at self.max_speed

        Args:
            increment(int): amount added to current speed
        """
        
        self.current_speed = min(
            self.current_speed + increment,
            self.max_speed)

    def reset_speed(self) -> None:
        """
        Set current speed to initial speed
        """
        self.current_speed = self.initial_speed

    def reset_serve(self) -> None:
        """
        Set serve offset and slide dir to initial offset and initial slide dir
        """
        self.serve_offset = SERVE_INITIAL_OFFSET
        self.serve_slide_dir = SERVE_INITIAL_SLIDE_DIR
    
    def reset(self, goal_side: str | None) -> None: 
        """
        Reset ball values after a goal.

        Moves the ball to starting position, restores speed and serve state, and sets new direction
        Args:
            goal_side(str): The side that scored the goal ("left", "right", or None),
        """

        self.x = float(X_CORD_CIRCLE)
        self.y = float(Y_CORD_CIRCLE)
        self.reset_speed()
        self.reset_serve()
        if goal_side is None:
            self.direction = random.choice([random.uniform(-35, 35),
                                            random.uniform(145, 215)])
        else:
            self.direction = self.choose_ball_direction(goal_side)

    def update_on_paddle(self, paddle: Paddle, side: str) -> None:
        """
        Render ball ocilating along the side facing the opponent of given paddle as part of serving

        Args:
            paddle(Paddle): the paddle on which the ball should be served from
            side(str): the side on which the ball should be served from ("left" or "right")
        """
        # Automatically oscillate between top (-1.0) and bottom (+1.0) of the paddle
        self.serve_offset += self.serve_slide_dir * self.serve_slide_speed
        if self.serve_offset >= 1.0:
            self.serve_offset = 1.0
            self.serve_slide_dir = -1
        elif self.serve_offset <= -1.0:
            self.serve_offset = -1.0
            self.serve_slide_dir = 1

        # Keep the ball positioned along the paddle's vertical span
        half_span = (paddle.rect.height / 2) - self.radius
        self.y = paddle.rect.centery + (self.serve_offset * half_span)

        if side == "left":
            self.x = paddle.rect.right + self.radius + 1
        else:
            self.x = paddle.rect.left - self.radius - 1

    def throw_from_paddle(self, side: str, max_angle: float = SERVE_MAX_ANGLE) -> None:
        """
        Launch the ball from the paddle with an angle based on its serve offset.
        Args:
            side:(str) The side the ball is launced from ("left" or "right")
            max_angle(float): The maximum angle in degrees at the paddle tips, default Shared.settings.SERVE_MAX_ANGLE
        """
        # Angle proportional to ball's position on paddle (-max_angle at top, 0° center, +max_angle bottom)
        angle = self.serve_offset * max_angle
        if side == "left":
            self.direction = angle % 360
        else:
            self.direction = (180 - angle) % 360

        self.reset_serve()
