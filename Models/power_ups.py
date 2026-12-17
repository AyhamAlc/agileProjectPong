import random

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
            self.next_ms = random.randint(self.min_ms, self.max_ms)   
            return True
        return False