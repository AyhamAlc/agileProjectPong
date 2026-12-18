"""
This module contains the InstructionsScreen class, which displays the game instructions to the player.
The instructions include controls and rules for both single-player and two-player modes.
The InstructionsScreen class inherits from ModalCard and provides a user interface for viewing the instructions.
The screen includes a return button to go back to the main menu.
The InstructionsScreen class handles user input events, such as mouse clicks and key presses, to navigate back to the main menu.
The instructions are displayed in a visually appealing format with headings, bullet points, and a return button.
The InstructionsScreen class is designed to be used within the game's main loop, allowing players to access the instructions at any time during gameplay.
"""

import pygame
from Shared.settings import COLORS
from Views.card import ModalCard
from Models.textrect import TextRect
from Shared.translations import t, get_font


class InstructionsScreen(ModalCard):

    def __init__(self, screen, mode = None):
        """
        mode:
                - menu: display the instructions screen with both playing mone and a return button to go back to the main menu
                - single: shows only Single Player instructions popup
                - double: shows only Two Player instructions popup

        args:
            screen: the pygame display surface to draw the instructions screen on
            mode: the mode of the instructions screen, can be "menu", "single", or "double". If None, it will show both modes with a return button to go back to the
        """
        
        super().__init__(screen, width = 820, height = 580)
        self.screen = screen
        self.mode = mode
        self.font_badge = get_font(20, bold=True)
        self.font_title = get_font(40, bold=True)
        self.font_sub = get_font(22)
        self.font_section = get_font(26, bold=True)
        self.font_body = get_font(22)
        self.font_button = get_font(24, bold=True)

        self.button_return = pygame.Rect(
            self.card_rect.centerx - 210, self.card_rect.bottom - 66, 420, 46
        )

        self.single_player_lines = [
            t("sp_controls"),
            t("sp_objective"),
            t("sp_game_over"),
            t("sp_scoring"),
        ]

        self.two_player_lines = [
            t("tp_controls"),
            t("tp_serving"),
            t("tp_throwing"),
            t("tp_game_over"),
        ]

        self.power_up_lines = [
            t("pu_appearence"),
            t("pu_pickup"),
            t("pu_paddle_increment"),
            t("pu_ball_decrease"),
        ]
   
    def draw(self):

        super().draw(self.screen)
        """
        Top badge:
        a badge at the top of the instructions card with the text "How to Play.
        """
        badge_rect = pygame.Rect(0, 0, 200, 26)
        badge_rect.center = (self.card_rect.centerx, self.card_rect.top + 32)
        pygame.draw.rect(self.screen, COLORS["mint"], badge_rect, width=1, border_radius=13)
        TextRect.draw_text_in(
            self.screen, badge_rect, t("how_to_play"), self.font_badge, COLORS["mint"], COLORS["card_bg"]
        )

        """
        Title & subtitle    
        """
        TextRect.draw_centered_text(
            self.screen,
            (self.card_rect.centerx, self.card_rect.top + 75),
            t("instructions"),
            self.font_title,
            COLORS["text_light"],
        )
        TextRect.draw_centered_text(
            self.screen,
            (self.card_rect.centerx, self.card_rect.top + 105),
            t("instructions_sub"),
            self.font_sub,
            COLORS["text_muted"],
        )

        left_margin = self.card_rect.left + 48
        content_width = self.card_rect.width - 96
        y = self.card_rect.top + 145
        
        """
        Single Player Section
        args:
            left_margin: the left margin of the text content area
            content_width: the width of the text content area
            y: the current y-coordinate for drawing text content    
        """
        
        if self.mode in [None, "menu", "single"]:
            header_sp = pygame.Rect(left_margin, y, content_width, 28)

            TextRect.draw_text_in(
                self.screen,
                header_sp,
                t("single_player_section"),
                self.font_section,
                COLORS["blueviolet"],
                (0, 0, 0, 0),
                horizontal="left",
            )
            y += 32

            for line in self.single_player_lines:
                line_rect = pygame.Rect(left_margin + 12, y, content_width - 12, 26)
                TextRect.draw_text_in(
                    self.screen,
                    line_rect,
                    f"• {line}",
                    self.font_body,
                    COLORS["text_light"],
                    (0, 0, 0, 0),
                    horizontal="left",
                )
                y += 28    

        # Divider
        if self.mode in ["menu", None]:
            y += 10
            pygame.draw.line(
                self.screen,
                COLORS["card_border"],
                (left_margin, y),
                (self.card_rect.right - 48, y),
                1,  
            )
            y += 18

        """
        Two Player Section
        args:
            left_margin: the left margin of the text content area
            content_width: the width of the text content area
            y: the current y-coordinate for drawing text content
        """
       
        if self.mode in [None, "menu", "double"]:
            header_tp = pygame.Rect(left_margin, y, content_width, 28)
            TextRect.draw_text_in(
                self.screen,
                header_tp,
                t("two_player_section"),
                self.font_section,
                COLORS["blueviolet"],
                (0, 0, 0, 0),
                horizontal="left",
            )
            y += 32

            for line in self.two_player_lines:
                line_rect = pygame.Rect(left_margin + 12, y, content_width - 12, 26)
                TextRect.draw_text_in(
                    self.screen,
                    line_rect,
                    f"• {line}",
                    self.font_body,
                    COLORS["text_light"],
                    (0, 0, 0, 0),
                    horizontal="left",
                )
                y += 28

            for line in self.power_up_lines:
                line_rect = pygame.Rect(left_margin + 12, y, content_width - 12, 26)
                TextRect.draw_text_in(
                    self.screen, line_rect, f"• {line}",
                    self.font_body, COLORS["text_light"], (0, 0, 0, 0),
                    horizontal="left",
                )
                y += 28
        

        """
        Return Button
        args:
            button_text: the text to display on the return button, which changes based on the mode
        """
        button_text = "Return to Menu" if self.mode in (None, "menu") else "Start Game"

        pygame.draw.rect(self.screen, COLORS["mint"], self.button_return, border_radius=8)
        TextRect.draw_text_in(
            self.screen,
            self.button_return,
            button_text,
            self.font_button,
            COLORS["text_dark"],
            (0, 0, 0, 0),
        )

    def run(self):
        running = True
        while running: 
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    raise SystemExit
                action = self.handle_event(event)
                if action == "menu":
                    running = False 
            self.screen.fill(COLORS["bg_color"])
            self.draw()
            pygame.display.flip()

            