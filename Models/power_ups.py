import random
import os
import pygame

IMAGE_PATH = os.path.join(
    os.path.dirname(__file__), "..", "Shared", "pics", "big_paddle_contrast.png"
)

def random_spawn_point(area, margin_x=120, margin_y=60):
    spawn_area = area.inflate(-2 * margin_x, -2 * margin_y)
    return (random.randint(spawn_area.left, spawn_area.right),
            random.randint(spawn_area.top, spawn_area.bottom))

def spawn_power_up(power_up, area, active_power_ups):
    power_up.rect.center = random_spawn_point(area)
    active_power_ups.append(power_up)

class PowerUpSpawner:
    def __init__(self, min_ms=5000, max_ms=15000):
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
    def __init__(self, image):
        self.image = image
        self.rect = self.image.get_rect()

        self.active = False
        self.timer = 0
        self.duration = 10000  # 10 seconds  #TODO determine how long the power-up must work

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