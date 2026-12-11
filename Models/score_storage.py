# ============================================================
# TODO: #99 Name Storage – MVP
# ============================================================
# DESIGN
# - Class: ScoreStorage   (this file: Models/score_storage.py)
# - Method: save_scores(player1, score1, player2, score2)
# - File: scores.json, fixed path built from Path(__file__)
# - Format: {"Name": [score, score, ...]}
# - Rules:
#     - save each player separately (no winner logic)
#     - skip a score of 0
#     - skip a score already in that player's list
#     - default names ("Player 1"/"Player 2") are saved as-is
#     - capitalization not handled (MVP)
# - Names: p1_name / p2_name, set in main.py's menu section (line 61)
# - Scores: p1_score / p2_score in main.py
#
# --- PART 1: build & test the class alone (no game) ---
# [ ] 1. Create class ScoreStorage with __init__ (store file path)
#        and save_scores(). Test from a throwaway test_scores.py
#        in the project root with made-up names/scores.
#        Check that scores.json appears and looks right.
# [ ] 2. Append: run the test twice with different scores,
#        confirm both are kept (load -> update -> write).
# [ ] 3. Duplicates: run twice with the same score,
#        confirm it only appears once.
# [ ] 4. Zero: call with a 0, confirm nothing is saved for that player.
# [ ] 5. Missing file: delete scores.json, run again,
#        confirm it creates a new file without crashing.
#
# --- PART 2: hook into the game (main.py) ---
# [ ] 6. Add print("game ended") at each end point:
#          - line 136-139: someone reaches TARGET_SCORE (runs once)
#          - line 96:  HUD exit button (X) mid-game
#          - line 88:  closing the window
#          - line 102/115/117: replay / menu / quit on game over screen
# [ ] 7. At those spots, print p1_name, p1_score, p2_name, p2_score
#        to confirm you can reach them.
# [ ] 8. Create one ScoreStorage object (before the loops),
#        swap the prints for storage.save_scores(...).
#        On replay: save BEFORE scores reset (lines 110-111).
# [ ] 9. Save once: add a flag (e.g. scores_saved = False),
#        set True after saving, reset to False at each new game
#        and on replay. Stops double saves when game over is
#        followed by menu/quit.
# [ ] 10. Test: full game to TARGET_SCORE, quit mid-game with X,
#         close the window, replay twice in a row.
#
# --- PART 3: wrap up ---
# [ ] 11. Decide: add scores.json to .gitignore?
# [ ] 12. Tell teammate the format: {"Name": [scores]}
# [ ] 13. Delete test_scores.py (don't commit it).
#
# --- LATER: 1-player mode (separate task) ---
# [ ] Time already tracked in scoreboard.past_ms (ms -> // 1000 = s)
# [ ] Add method e.g. save_time(name, seconds)
# [ ] Agree format with teammate (e.g. "1p"/"2p" sections)
# [ ] Find where a 1-player game ends (may differ from 2p)
# ============================================================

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
    