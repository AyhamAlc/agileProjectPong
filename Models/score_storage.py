import pygame
import json
from pathlib import Path

class ScoreStorage:
    """
    Storage of game scores from played games
    """
    def __init__(self) -> None:
        """
        Initialize
        """
        # build the path to Data/scores.json, starting from this file's location
        self.scores_path = Path(__file__).parent.parent/ "Data"/ "scores.json"
        # create the Data folder if it's missing
        self.scores_path.parent.mkdir(parents=True, exist_ok=True)
        # create scores.json with an empty dictionary if it's missing
        if not self.scores_path.exists():
            with open(self.scores_path, "w") as file:
                json.dump({}, file)

        # build the path to Data/times.json, starting from this file's location
        self.times_path = Path(__file__).parent.parent/ "Data"/ "times.json"
        # create the Data folder if it's missing
        self.times_path.parent.mkdir(parents=True, exist_ok=True)
        # create times.json with an empty dictionary if it's missing
        if not self.times_path.exists():
            with open(self.times_path, "w") as file:
                json.dump({}, file)


    def save_scores(self, player1:str, score1:int, player2:str, score2:int) -> None:
        """
        Append player scores to score file

        Args:
            player1(str): left player name
            score1(int): left player score
            player2(str): right player name
            score2(int): right player score
        """
        #load current scores
        with open(self.scores_path, "r") as file:
            scores = json.load(file)
        #update the dictionary
        for name, score in [(player1, score1), (player2, score2)]:

            if name not in scores:
                scores[name] = []
                # Save every match result, including zero and duplicates
            scores[name].append(score)
        # Save updated scores        
        with open(self.scores_path, "w") as file:
                json.dump(scores, file, indent=4)

    def save_time(self, name:str, seconds:int) -> None:
        """
        Save single player time

        Args:
            name(str): player name
            seconds(int): playtime that round
        """
        #load current times
        with open(self.times_path, "r") as file:
            times = json.load(file)
        #update the dictionary
        if seconds == 0:
            return
        if name not in times:
            times[name] = []
        if seconds not in times[name]:
            times[name].append(seconds)
        with open(self.times_path, "w") as file:
            json.dump(times, file)
    