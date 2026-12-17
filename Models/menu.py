import pygame
from Models.textrect import TextRect
import Shared.settings
from Views.instruction import InstructionsScreen
from Shared.translations import t, get_font, next_language, get_language, LANGUAGES
from Shared.sfx import sfx

button_bg = Shared.settings.COLORS["mint"]
hover_color = Shared.settings.COLORS['mint_hover']

menu_key = {
    "Play": "play",
    "High Scores": "high_scores",
    "Tutorial": "tutorial",
    "Quit": "quit",
    "Settings": "settings",
    "1 player": "one_player",
    "2 players": "two_player",
    "Back": "back",
    "Ball color": "ball_color",
    "Paddle color": "paddle_color",
    "Table color": "table_color",
    "Language": "language",
}

# here is my list of menu_options = ["Start","Options", "Quit"] # for now
# I need to draw my menu text box woth title "Pong Game" and a button for each menu option stacked 
# I need to handle that when the game ends - the start menu appears
# I need two ways to activate each button. One by clicking with a mouse and the other by pressing a number?
# Start starts the game obviously, the game ending loop brings you back to the start menu, 
# and then quit closes all pygame windows and stops the menu loop, main loop and game loop?

class Button:
    """A clickable rectangle with a text label."""
    def __init__(
            self, 
            text:str, 
            center:int, 
            font:pygame.font.Font, 
            width:int=300,
            height:int=70, 
            color:pygame.Color=button_bg,
            hover_color:pygame.Color=hover_color,
            font_size:int=50
            ) -> None:
        """
        Initialize a button
        Args:
            text(str): button label
            center(int): central point of button
            font(pygame.font.Font): text font
            width(int): width of button, default = 300
            height(int): height of button, default = 70
            color(pygame.Color): button color
            hover_color(pygame.Color): button color on hover
            font_size(int): text size, default = 50
        """
        self.text = text
        self.font = font
        self.color = color
        self.hover_color = hover_color
        self.rect = pygame.Rect(0, 0, width, height)
        self.rect.center = center
        self.font_size = font_size

    def draw(self, surface:pygame.Surface) -> None:
        """
        Draw self on given surface

        Args:
            surface(pygame.Surface): The surface to draw on
        """
        mouse_pos = pygame.mouse.get_pos()
        color = self.hover_color if self.rect.collidepoint(mouse_pos) else self.color
        pygame.draw.rect(surface, color, self.rect, border_radius=10)
        pygame.draw.rect(surface, color, self.rect, border_radius=30)
        label = t(menu_key[self.text]) if self.text in menu_key else self.text
        TextRect.draw_text_in(
            surface,
            self.rect,
            label,
            get_font(self.font_size),
            "black",
            (0, 0, 0, 0)  # Transparent background for the text (to keep the rounded corners of the button visible)
        )

    def is_clicked(self, mouse_pos:tuple[int, int]) -> bool:
        return self.rect.collidepoint(mouse_pos)

class Menu:
    """
    Start menu of Pong game
    """
    def __init__(self, x:int, y:int, width:int, height:int, bg_color:pygame.Color) -> None:
        """
        Initialize the start menu

        Args:
            x: horizontal position
            y: vertical position
            width: menu width
            height: menu height
            bg_color: menu background color
        """
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.rect = pygame.Rect(x, y, width, height)

        # look
        self.bg_color = bg_color
        self.title_font = pygame.font.Font(None, 80)
        self.button_font = pygame.font.Font(None, 50)
        self.settings_font = pygame.font.Font(None, 30)

        # buttons
        self.options = ["Play", "High Scores", "Tutorial", "Quit"]
        self.buttons = []
        for i, option in enumerate(self.options):
            center = (width // 2, 270 + i * 95)
            self.buttons.append(Button(option, center, self.button_font))
        self.corner_button = Button("Settings", (self.width - 90, 40), self.settings_font, width=150, height=50, font_size=30)

    def draw(self, surface:pygame.Surface) -> None:
        """
        Draw self on given surface

        Args:
            surface(pygame.Surface): the surface to draw on
        """
        # clear the window
        surface.fill(self.bg_color)

        # write the title
        title_str = t("game_title")
        title_rect = get_font(80).render(title_str, True, "white").get_rect(
            center=(self.width // 2, 140)
        )
        TextRect.draw_text_in(
            surface,
            title_rect,
            title_str,
            get_font(80),
            "white",
            self.bg_color,
        )
        # draw the buttons
        for button in self.buttons:
            button.draw(surface)
        self.corner_button.draw(surface)


    def run(self, surface:pygame.Surface) -> str:
        """
        Run menu untill an option is selected

        Args:
            surface(pygame.Surface): the surface to draw on
        
        Returns:
            option(str): Selected option
        """
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return "quit"
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if self.corner_button.is_clicked(event.pos):
                            sfx.play_sound(sfx.click)
                            return "settings"
                    for button in self.buttons:
                        if button.is_clicked(event.pos):
                            sfx.play_sound(sfx.click)
                            return button.text.lower()   # "1 player", "2 player", or "Quit"
                    
            self.draw(surface)
            pygame.display.flip()

    def run_instructions(self, screen:pygame.Surface, bg_color:pygame.Color) -> str:
        """
        Display instructions screen untill user returns to "menu"

        Args:
            screen(pygame.Surface): the surface to draw on

        Returns:
            option(str): "menu"
        """
        view = InstructionsScreen(screen)
        clock = pygame.time.Clock()

        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    raise SystemExit
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if view.button_return.collidepoint(event.pos):
                        sfx.play_sound(sfx.click)
                        return "menu"
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    sfx.play_sound(sfx.click)
                    return "menu"

            screen.fill(bg_color)
            view.draw()
            pygame.display.flip()
            clock.tick(60)

class SelectModeScreen:
    """
    Game mode selector
    """
    def __init__(self,screen:pygame.Surface, bg_color: pygame.Color) -> None:
        """
        Initialize the game mode selector menu

        Args:
            screen(pygame.Surface): the surface to draw on
            bg_color(pygame.Color): the background color
        """
        self.screen = screen
        self.bg_color = bg_color
        

        self.title_font = pygame.font.Font(None, 80)
        self.button_font = pygame.font.Font(None, 50)

         # buttons
        self.options = ["1 player", "2 players", "Back"]
        self.buttons = []
        self.results = ["single", "two", "back"]
        for i, option in enumerate(self.options):
             center = (screen.get_width() // 2, 300 + i * 100)
             self.buttons.append(Button(option, center, self.button_font))

    def run(self,screen:pygame.Surface) -> str:
         """
         Display the mode-selector menu untill a mode is selected

         Args:
            screen(pygame.Surface): the surface to draw on
        
        Returns:
            mode(str): The selected mode, "single", "two", or "back"
         """
         clock = pygame.time.Clock()
         title = get_font(80).render(t("select_mode"), True, "white")  # was self.title_font
         title_rect = title.get_rect(center=(screen.get_width() // 2, 150))

         while True:
             for event in pygame.event.get():
                 if event.type == pygame.QUIT:
                     pygame.quit()
                     raise SystemExit
                 if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                     for i, button in enumerate(self.buttons):
                           if button.is_clicked(event.pos):
                               sfx.play_sound(sfx.click)
                               return self.results[i]

             self.screen.fill(self.bg_color)
             self.screen.blit(title, title_rect)
             for button in self.buttons:
                 button.draw(self.screen)
             pygame.display.flip()
             clock.tick(60)

class SettingsScreen:
    """
    Game settings menu
    """
    def __init__(self, screen:pygame.Surface, bg_color:pygame.Color) -> None:
        """
        Initialize the game settings screen

        Args:
            screen(pygame.Surface): the surface to draw on
            bg_color(pygame.Color): thr background color of the menu
        """
        self.screen = screen
        self.bg_color = bg_color
        self.button_font = pygame.font.Font(None, 50)

        cx = screen.get_width() // 2
        self.options = ["Ball color", "Paddle color", "Table color", "Language", "Back"]
        self.buttons = []
        for i, option in enumerate(self.options):
            center = (cx - 40, 250 + i * 85)
            self.buttons.append(Button(option, center, self.button_font))

    def draw_swatch(self, button:Button, color:pygame.Color) -> None:
        """
        Draw a color swatch besides given button

        Args:
            button(Button): the button used to position the swatch
            color(pygame.Color): swatch color
        """
        swatch = pygame.Rect(button.rect.right + 20, 0, 50, 50)
        swatch.centery = button.rect.centery
        pygame.draw.rect(self.screen, color, swatch, border_radius=8)
        pygame.draw.rect(self.screen, "white", swatch, width=2, border_radius=8)

    def draw_language_name(self, button:Button) -> None:
        """
        Draw the current language name beside given button

        Args:
            button(Button): the button used to position the name
        """
        name = get_font(36).render(LANGUAGES[get_language()], True, "white")
        self.screen.blit(name, name.get_rect(midleft=(button.rect.right + 20, button.rect.centery)))

    def run(self, screen:pygame.Surface) -> str:
        """
        Display settings screen untill uer returns to the menu

        Args:
            screen(pygame.Surface): the surface to draw on
        
        Returns:
            optuin(str): "menu"
        """        
        clock = pygame.time.Clock()
        ball = Shared.settings.BALL_COLORS
        paddle = Shared.settings.PADDLE_COLORS
        table = Shared.settings.TABLE_COLORS

        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    raise SystemExit
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    sfx.play_sound(sfx.click)
                    return "menu"
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if self.buttons[0].is_clicked(event.pos):
                        sfx.play_sound(sfx.click)
                        ball.append(ball.pop(0))
                    elif self.buttons[1].is_clicked(event.pos):
                        sfx.play_sound(sfx.click)
                        paddle.append(paddle.pop(0))
                    elif self.buttons[2].is_clicked(event.pos):
                        sfx.play_sound(sfx.click)
                        table.append(table.pop(0))
                    elif self.buttons[3].is_clicked(event.pos):
                        sfx.play_sound(sfx.click)
                        next_language()
                    elif self.buttons[4].is_clicked(event.pos):
                        sfx.play_sound(sfx.click)
                        return "menu"

            self.screen.fill(self.bg_color)

            # title is worked out every frame so it changes with the language
            title_str = t("settings")
            title_rect = get_font(80).render(title_str, True, "white").get_rect(  # was self.title_font
                center=(screen.get_width() // 2, 140)
            )
            TextRect.draw_text_in(
                self.screen, title_rect, title_str, get_font(80), "white", self.bg_color  # was self.title_font
            )

            for button in self.buttons:
                button.draw(self.screen)
            self.draw_swatch(self.buttons[0], ball[0])
            self.draw_swatch(self.buttons[1], paddle[0])
            self.draw_swatch(self.buttons[2], table[0])
            self.draw_language_name(self.buttons[3])
            pygame.display.flip()
            clock.tick(60)