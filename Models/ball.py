import pygame
import math
import random
from Shared.settings import X_CORD_CIRCLE, Y_CORD_CIRCLE, RADIUS, BALL_COLOR , BALL_INITIAL_SPEED, BALL_MAX_SPEED

class ball:

    def __init__(self):
        self.x = float(X_CORD_CIRCLE)
        self.y = float(Y_CORD_CIRCLE)
        self.radius = RADIUS
        self.color = BALL_COLOR
        self.initial_speed = BALL_INITIAL_SPEED
        self.current_speed = BALL_INITIAL_SPEED
        self.max_speed = BALL_MAX_SPEED
        self.direction = random.choice([random.uniform(-35, 35), random.uniform(145, 215)]) # Random initial direction


    def draw(self, surface):
        pygame.draw.circle(surface, self.color, (self.x, self.y), self.radius)


    def ball_movement(self):
        """
        Move the ball at its configured speed in the given direction.

        Args:
            direction: Angle in degrees, where 0 is to the right and 90 is down
        """
        rad = math.radians(self.direction)

        self.x += self.current_speed * math.cos(rad)
        self.y += self.current_speed * math.sin(rad)

    def choose_ball_direction(self, goal_side):
                if goal_side == "left":
                    return random.uniform(145, 215)
                else:
                    return random.uniform(-35, 35)  

    def increase_speed(self, increment):
        self.current_speed = min(
            self.current_speed + increment,
            self.max_speed)

    def reset_speed(self):
        self.current_speed = self.initial_speed
    
    def reset(self, goal_side):

        self.x = float(X_CORD_CIRCLE)
        self.y = float(Y_CORD_CIRCLE)
        self.reset_speed()
        if goal_side is None:
            self.direction = random.choice([random.uniform(-35, 35),
                                            random.uniform(145, 215)])
        else:
            self.direction = self.choose_ball_direction(goal_side)

