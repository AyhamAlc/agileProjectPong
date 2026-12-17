# counting rules for rally during playing. Rally means the ball is hit back and forth between players without any faults. The rally ends when a player fails to return the ball properly, resulting in a point for the opponent.

class RallyCounter:
    def __init__(self):
        self.rally_count = 0

    def increment_rally(self):
        self.rally_count += 1

    def reset_rally(self):
        self.rally_count = 0

    def get_rally_count(self):
        return self.rally_count