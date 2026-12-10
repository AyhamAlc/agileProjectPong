import pygame
from Models.textrect import TextRect
import Shared.settings
from Views.instruction import InstructionsScreen

button_bg = Shared.settings.COLORS["mint"]
hover_color = Shared.settings.COLORS['mint_hover']

# here is my list of menu_options = ["Start","Options", "Quit"] # for now
# I need to draw my menu text box woth title "Pong Game" and a button for each menu option stacked 
# I need to handle that when the game ends - the start menu appears
# I need two ways to activate each button. One by clicking with a mouse and the other by pressing a number?
# Start starts the game obviously, the game ending loop brings you back to the start menu, 
# and then quit closes all pygame windows and stops the menu loop, main loop and game loop?

class Button:
    """A clickable rectangle with a text label."""

    def __init__(self, text, center, font, width=300, height=70, color=button_bg, hover_color=hover_color):
        self.text = text
        self.font = font
        self.color = color
        self.hover_color = hover_color
        self.rect = pygame.Rect(0, 0, width, height)
        self.rect.center = center

    def draw(self, surface):
        mouse_pos = pygame.mouse.get_pos()
        color = self.hover_color if self.rect.collidepoint(mouse_pos) else self.color
        pygame.draw.rect(surface, color, self.rect, border_radius=10)
        pygame.draw.rect(surface, color, self.rect, border_radius=30)
        TextRect.draw_text_in(
            surface,
            self.rect,
            self.text,
            self.font,
            "black",
            (0, 0, 0, 0)  # Transparent background for the text (to keep the rounded corners of the button visible)
        )

    def is_clicked(self, mouse_pos):
        return self.rect.collidepoint(mouse_pos)

class Menu:
    """
    This is the Start Menu for our game of Pong

    """
    def __init__(self, x, y, width, height, bg_color):
        # position and size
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
        self.corner_button = Button("Settings", (self.width - 90, 40), self.settings_font, width=150, height=50)

    def draw(self, surface):
        # clear the window
        surface.fill(self.bg_color)

        # write the title
        title_str = "Pong Game"
        title_rect = self.title_font.render(title_str, True, "white").get_rect(
            center=(self.width // 2, 140)
        )
        TextRect.draw_text_in(
            surface,
            title_rect,
            title_str,
            self.title_font,
            "white",
            self.bg_color,
        )
        # draw the buttons
        for button in self.buttons:
            button.draw(surface)
        self.corner_button.draw(surface)


    def run(self, surface):
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return "quit"
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if self.corner_button.is_clicked(event.pos):
                            return "settings"
                    for button in self.buttons:
                        if button.is_clicked(event.pos):
                            return button.text.lower()   # "1 player", "2 player", or "Quit"
                    
            self.draw(surface)
            pygame.display.flip()

    def run_instructions(self, screen, bg_color):

        view = InstructionsScreen(screen)
        clock = pygame.time.Clock()

        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    raise SystemExit
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if view.button_return.collidepoint(event.pos):
                        return "menu"
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    return "menu"

            screen.fill(bg_color)
            view.draw()
            pygame.display.flip()
            clock.tick(60)

class SelectModeScreen:
    def __init__(self,screen,bg_color, ):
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

    def run(self,screen):
         clock = pygame.time.Clock()
         title = self.title_font.render("Select mode", True, "white")
         title_rect = title.get_rect(center=(screen.get_width() // 2, 150))

         while True:
             for event in pygame.event.get():
                 if event.type == pygame.QUIT:
                     pygame.quit()
                     raise SystemExit
                 if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                     for i, button in enumerate(self.buttons):
                           if button.is_clicked(event.pos):
                               return self.results[i]

             self.screen.fill(self.bg_color)
             self.screen.blit(title, title_rect)
             for button in self.buttons:
                 button.draw(self.screen)
             pygame.display.flip()
             clock.tick(60)

class SettingsScreen:
    
    def __init__(self, screen, bg_color):
        self.screen = screen
        self.bg_color = bg_color
        self.title_font = pygame.font.Font(None, 80)
        self.button_font = pygame.font.Font(None, 50)

        cx = screen.get_width() // 2
        self.options = ["Ball color", "Paddle color", "Table color", "Back"]
        self.buttons = []
        for i, option in enumerate(self.options):
            center = (cx - 40, 270 + i * 95)
            self.buttons.append(Button(option, center, self.button_font))

    def draw_swatch(self, button, color):
        swatch = pygame.Rect(button.rect.right + 20, 0, 50, 50)
        swatch.centery = button.rect.centery
        pygame.draw.rect(self.screen, color, swatch, border_radius=8)
        pygame.draw.rect(self.screen, "white", swatch, width=2, border_radius=8)

    def run(self, screen):
        clock = pygame.time.Clock()
        title_str = "Settings"
        title_rect = self.title_font.render(title_str, True, "white").get_rect(
            center=(screen.get_width() // 2, 140)
        )
        ball = Shared.settings.BALL_COLORS
        paddle = Shared.settings.PADDLE_COLORS
        table = Shared.settings.TABLE_COLORS

        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    raise SystemExit
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    return "menu"
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if self.buttons[0].is_clicked(event.pos):
                        ball.append(ball.pop(0))
                    elif self.buttons[1].is_clicked(event.pos):
                        paddle.append(paddle.pop(0))
                    elif self.buttons[2].is_clicked(event.pos):
                        table.append(table.pop(0))
                    elif self.buttons[3].is_clicked(event.pos):
                        return "menu"

            self.screen.fill(self.bg_color)
            TextRect.draw_text_in(
                self.screen, title_rect, title_str, self.title_font, "white", self.bg_color
            )
            for button in (self.buttons[0], self.buttons[1], self.buttons[2], self.buttons[3]):
                button.draw(self.screen)
            self.draw_swatch(self.buttons[0], ball[0])
            self.draw_swatch(self.buttons[1], paddle[0])
            self.draw_swatch(self.buttons[2], table[0])
            pygame.display.flip()
            clock.tick(60)