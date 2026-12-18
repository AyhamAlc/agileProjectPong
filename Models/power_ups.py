import random
import os
import math
import pygame

SPRITES_DIR = os.path.join(
    os.path.dirname(__file__), "..", "Data", "sprites"
)
PADDLE_INCREASE_IMAGE = os.path.join(SPRITES_DIR, "paddleIncrease.png")
PADDLE_DECREASE_IMAGE = os.path.join(SPRITES_DIR, "paddleDecrease.png")
BALL_SIZE_DECREASE_IMAGE = os.path.join(SPRITES_DIR, "ballSizeDecrease.png")

def random_spawn_point(area, margin_x=120, margin_y=60):
    spawn_area = area.inflate(-2 * margin_x, -2 * margin_y)
    return (random.randint(spawn_area.left, spawn_area.right),
            random.randint(spawn_area.top, spawn_area.bottom))

def spawn_power_up(power_up, area, active_power_ups):
    if active_power_ups:
        return  # Do not spawn if there are already active power-ups
    power_up.rect.center = random_spawn_point(area)
    active_power_ups.append(power_up)

def random_power_up():
    """
    Pick a random gadget (1-3) and return a new instance of it.
    """
    number = random.randint(1, 3)

    if number == 1:
        return PaddleIncrementPowerUp()
    elif number == 2:
        return PaddleDecrementPowerUp()
    else:
        return BallSizeDecreasePowerUp()  

class PowerUpSpawner:
    def __init__(self, min_ms=15000, max_ms=20000, max_on_field=1):
        self.min_ms = min_ms
        self.max_ms = max_ms
        self.max_on_field = max_on_field
        self.timer = 0
        self.next_ms = random.randint(min_ms, max_ms)

    def update(self, dt, active_count):
        if active_count >= self.max_on_field:
            self.timer = 0  
            return False
        
        self.timer += dt
        if self.timer >= self.next_ms:
            self.timer = 0
            self.next_ms = random.randint(self.min_ms, self.max_ms)   #TODO determine when the Power Up must spawn(now it's random)
            return True
        return False

class PaddleIncrementPowerUp:
    targets_opponent = False  # This power-up affects the paddle that hits it, not the opponent's paddle
    def __init__(self, image = PADDLE_INCREASE_IMAGE, size=(100, 100)):
        self.image = pygame.image.load(image).convert_alpha()
        self.image = pygame.transform.smoothscale(self.image, size)
        self.rect = self.image.get_rect()

        self.active = False
        self.timer = 0
        self.duration = 10000  # 10 seconds  #TODO determine how long the power-up must work

        self.paddle = None
        self.original_height = None

    # PaddleIncrementPowerUp
    def activate(self, paddles, ball, side):
        self.deactivate()
        self.paddle = paddles[side]
        self.original_height = self.paddle.rect.height
        self._set_height(int(self.original_height * 1.5))
        self.active = True
        self.timer = 0

    def on_paddle_hit(self,hit_side):
        pass

    def update(self, dt):
        if not self.active:
            return
        self.timer += dt
        if self.timer >= self.duration:
            self.deactivate()

    def deactivate(self):
        if self.active:
            self._set_height(self.original_height)
            self.active = False

    def _set_height(self, height):
        center = self.paddle.rect.center
        self.paddle.rect.height = height
        self.paddle.rect.center = center

class PaddleDecrementPowerUp:
    targets_opponent = True
    def __init__(self, image = PADDLE_DECREASE_IMAGE, size=(100, 100)):
        self.image = pygame.image.load(image).convert_alpha()
        self.image = pygame.transform.smoothscale(self.image, size)
        self.rect = self.image.get_rect()

        self.active = False
        self.timer = 0
        self.duration = 10000  # 10 seconds  #TODO determine how long the power-up must work

        self.paddle = None
        self.original_height = None

    # PaddleDecrementPowerUp
    def activate(self, paddles, ball, side):
        self.deactivate()
        self.paddle = paddles[side]
        self.original_height = self.paddle.rect.height
        self._set_height(int(self.original_height * 0.7))
        self.active = True
        self.timer = 0

    def on_paddle_hit(self,hit_side):
        pass

    def update(self, dt):
        if not self.active:
            return
        self.timer += dt
        if self.timer >= self.duration:
            self.deactivate()

    def deactivate(self):
        if self.active:
            self._set_height(self.original_height)
            self.active = False

    def _set_height(self, height):
        center = self.paddle.rect.center
        self.paddle.rect.height = height
        self.paddle.rect.center = center

class BallSizeDecreasePowerUp:
    targets_opponent = False  # This power-up affects the ball, not the opponent's paddle
    def __init__(self, image= BALL_SIZE_DECREASE_IMAGE, size=(100, 100)):
        self.image = pygame.image.load(image).convert_alpha()
        self.image = pygame.transform.smoothscale(self.image, size)
        self.rect = self.image.get_rect()

        self.active = False
        self.factor = 0.5      
        self.max_hits = 5      

        self.ball = None
        self.side = None      
        self.original_radius = None
        self.is_small = False
        self.hits = 0

    # BallSizeDecreasePowerUp
    def activate(self, paddles, ball, side):
        self.deactivate()
        self.ball = ball
        self.side = side
        self.original_radius = ball.radius
        self.hits = 0
        self.active = True

    def update(self, dt):
        if not self.active:
            return
        small = self._moving_to_enemy()
        if small and not self.is_small:
            self.ball.radius = max(1, int(self.original_radius * self.factor))
            self.is_small = True
        elif not small and self.is_small:
            self.ball.radius = self.original_radius
            self.is_small = False

    def on_paddle_hit(self, hit_side):
        if not self.active:
            return
        self.hits += 1
        if self.hits >= self.max_hits:
            if self.is_small:
                delta = self.original_radius - self.ball.radius
                self.ball.x += delta if hit_side == "left" else -delta
            self.deactivate()

    def deactivate(self):
        if self.active:
            self.ball.radius = self.original_radius
            self.active = False
            self.is_small = False

    def _moving_to_enemy(self):
        moving_right = math.cos(math.radians(self.ball.direction)) > 0
        return moving_right if self.side == "left" else not moving_right