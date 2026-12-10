import pygame
import math
import random
from Shared.settings import X_CORD_CIRCLE, Y_CORD_CIRCLE, RADIUS, BALL_COLORS, BALL_INITIAL_SPEED, BALL_MAX_SPEED, SERVE_INITIAL_OFFSET, SERVE_INITIAL_SLIDE_DIR, SERVE_SLIDE_SPEED, SERVE_MAX_ANGLE

class ball:
    """Represents the game ball."""
    def __init__(self):
        """Initialize the ball with default properties.
        args: 
            x: initial x-coordinate of the ball center
            y: initial y-coordinate of the ball center
            radius: radius of the ball in pixels
            color: color of the ball (RGB tuple)
            initial_speed: initial speed of the ball in pixels per frame
            current_speed: current speed of the ball in pixels per frame
            max_speed: maximum speed of the ball in pixels per frame
            direction: angle in degrees representing the direction of movement (0 is right, 90 is down)
            serve_offset: normalized position along paddle for serving (-1.0 = top, 0.0 = center, 1.0 = bottom)
            serve_slide_dir: direction of slide during serve (1 = down, -1 = up)
            serve_slide_speed: speed at which the ball oscillates along the paddle during serve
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

    def draw(self, surface): # Draw the ball on the given surface.
        pygame.draw.circle(surface, self.color, (self.x, self.y), self.radius)


    def ball_movement(self):
        """
        Move the ball at its configured speed in the given direction.

        Args:
            direction: Angle in degrees, where 0 is to the right and 90 is down
            speed: Speed at which the ball moves
        """
        rad = math.radians(self.direction)

        self.x += self.current_speed * math.cos(rad)
        self.y += self.current_speed * math.sin(rad)

    def choose_ball_direction(self, goal_side):
        """
        Choose a new direction for the ball after a goal, based on which side scored.
        Args:
            goal_side: The side that scored the goal ("left" or "right")
        Returns:
            float: A new direction angle in degrees for the ball
        """
        if goal_side is None:
            return random.choice([random.uniform(-35, 35), random.uniform(145, 215)])
        else:
            if goal_side == "left":
                return random.uniform(145, 215)
            else:
                return random.uniform(-35, 35)  

    def increase_speed(self, increment): # Increase the ball's speed by a given increment, up to the maximum speed.
        self.current_speed = min(
            self.current_speed + increment,
            self.max_speed)

    def reset_speed(self): # Reset the ball's speed to its initial speed.
        self.current_speed = self.initial_speed

    def reset_serve(self) -> None: # Reset the ball's serve offset and slide direction to their initial values.
        self.serve_offset = SERVE_INITIAL_OFFSET
        self.serve_slide_dir = SERVE_INITIAL_SLIDE_DIR
    
    def reset(self, goal_side): 
        """Reset the ball's position, speed, and direction after a goal.
        Args:
            goal_side: The side that scored the goal ("left" or "right"), or None if no goal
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

    def update_on_paddle(self, paddle, side: str) -> None:
        """ Update the ball's position to follow the paddle during a serve.
        Args:
            paddle: The paddle object to follow
            side: The side of the paddle ("left" or "right")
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
        """ Launch the ball from the paddle with an angle based on its position.
        Args:
            side: The side of the paddle ("left" or "right")
            max_angle: The maximum angle in degrees at the paddle tips
        """
        # Angle proportional to ball's position on paddle (-max_angle at top, 0° center, +max_angle bottom)
        angle = self.serve_offset * max_angle
        if side == "left":
            self.direction = angle % 360
        else:
            self.direction = (180 - angle) % 360

        self.reset_serve()
