"""
Sound effect management for the game.
"""
import os
import pygame
from Shared.settings import CLICK_SFX_PATH, PADDLE_HIT_SFX_PATH, WALL_HIT_SFX_PATH, GOAL_SFX_PATH, SINGLE_PLAYER_END_SFX_PATH, TWO_PLAYER_END_SFX_PATH, BGM_PATH, BGM_VOLUME, SFX_VOLUME


class SFX:
    """Centralized maneger for background music and all game/UI sound effects"""

    def __init__(self):       

        self.enabled = False
        self.muted = False

        try: 
            if not pygame.mixer.get_init():
                pygame.mixer.init()

            self.enabled = True
        except pygame.error as e:
            self.enabled = False


        self.click = self.load_sound(CLICK_SFX_PATH)
        self.paddle_hit = self.load_sound(PADDLE_HIT_SFX_PATH)
        self.wall_hit = self.load_sound(WALL_HIT_SFX_PATH)
        self.goal = self.load_sound(GOAL_SFX_PATH)
        self.single_player_end = self.load_sound(SINGLE_PLAYER_END_SFX_PATH)
        self.two_player_end = self.load_sound(TWO_PLAYER_END_SFX_PATH)

    def load_sound(self, path: str):
        """Load a sound effect from the given path."""

        if self.enabled and os.path.exists(path):
            sound = pygame.mixer.Sound(path)
            sound.set_volume(SFX_VOLUME)
            return sound
        return None

    def play_sound(self, sound):
        """Play a sound effect if sound is enabled and not muted"""

        if self.enabled and not self.muted and sound:
            sound.play()
    
    def play_bgm(self):
        """Play background music in a loop."""

        if self.enabled and not self.muted and os.path.exists(BGM_PATH):
            pygame.mixer.music.load(BGM_PATH)
            pygame.mixer.music.set_volume(BGM_VOLUME)
            pygame.mixer.music.play(-1)  # Loop indefinitely

    def pause_bgm(self):
        """Pause the background music."""

        if self.enabled:
            pygame.mixer.music.pause()

    def unpause_bgm(self):
        """Unpause the background music."""

        if self.enabled:
            pygame.mixer.music.unpause()

    def sound_mute(self):
        """Mute all sounds and background music."""

        self.muted = not self.muted
        if self.enabled:
            pygame.mixer.music.set_volume(0 if self.muted else BGM_VOLUME)


    def play_click(self):
        """Play the click sound effect."""

        self.play_sound(self.click)

    def play_paddle_hit(self):
        """Play the paddle hit sound effect."""

        self.play_sound(self.paddle_hit)

    def play_wall_hit(self):
        """Play the wall hit sound effect."""

        self.play_sound(self.wall_hit)

    def play_goal(self):
        """Play the goal sound effect."""

        self.play_sound(self.goal)

    def game_over(self, single_player: bool):
        """Play the game over sound effect based on the game mode."""

        if single_player:
            self.play_sound(self.single_player_end)
        else:
            self.play_sound(self.two_player_end)
sfx = SFX()