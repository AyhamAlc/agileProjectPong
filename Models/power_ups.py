import random
import os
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
        return PaddleIncrementPowerUp()  # TODO: PaddleDecrementPowerUp()
    else:
        return PaddleIncrementPowerUp()  # TODO: BallSizeDecreasePowerUp()

class PowerUpSpawner:
    def __init__(self, min_ms=8000, max_ms=15000):
        self.min_ms = min_ms
        self.max_ms = max_ms
        self.timer = 0
        self.next_ms = random.randint(min_ms, max_ms)

    def update(self, dt):
        self.timer += dt
        if self.timer >= self.next_ms:
            self.timer = 0
            self.next_ms = random.randint(self.min_ms, self.max_ms)   #TODO determine when the Power Up must spawn(now it's random)
            return True
        return False

class PaddleIncrementPowerUp:
    def __init__(self, image = PADDLE_INCREASE_IMAGE, size=(100, 100)):
        self.image = pygame.image.load(image).convert_alpha()
        self.image = pygame.transform.smoothscale(self.image, size)
        self.rect = self.image.get_rect()

        self.active = False
        self.timer = 0
        self.duration = 5000  # 5 seconds  #TODO determine how long the power-up must work

        self.paddle = None
        self.original_height = None

    def activate(self, paddle):
        self.deactivate()  
        self.paddle = paddle
        self.original_height = paddle.rect.height
        self._set_height(int(self.original_height * 1.5))
        self.active = True
        self.timer = 0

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