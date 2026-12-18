import pygame
from Shared.settings import LEFT_ALIGNMENT as LEFT
from Shared.settings import CENTER_ALIGNMENT as CENTER
from Shared.settings import RIGHT_ALIGNMENT as RIGHT
from Shared.settings import TOP_ALIGNMENT as TOP
from Shared.settings import BOTTOM_ALIGNMENT as BOTTOM
from Shared.settings import HORIZONTAL_ALIGNMENT as HORIZONTAL
from Shared.settings import VERTICAL_ALIGNMENT as VERTICAL

class TextRect(pygame.Rect):
    """
    Expands pygame.Rect for the presentation and styling of text

    Use instead of pygame.Rect where text is to be displayed
    """
    def __init__(
            self, 
            left:int, 
            top:int, 
            width:int, 
            height:int,
            text:str,
            text_color:pygame.Color,
            bg_color:pygame.Color,
            font:pygame.Font,
            vertical_alignment: str,
            horizontal_alignment: str,
            wrap_text:bool = False,
            fit_width: bool = False,
            fit_height: bool = False,
            padding:tuple[int, int, int, int]=(0,0,0,0)
            ) -> None:
        
        """
        Initialize a TextRect at (left, top) coordinates

        Args:
            left(int): x-coordinate of rect left edge
            top(int): y-coorindate of rect top edge
            width(int): rect width in pixels
            height(int): rect height in pixels
            text(str): the text to display
            text_color(pygame.Color): color to display text in
            bg_color(pygame.Color): color for the background rect
            font(pygame.Font): the font to use for the text
            vertical_alignment(str): text allignment in the rect
            horizontal_alignment(str): text allignment in the rect
            wrap_text(bool): boolean to determine if the text should wrap to fith the width, default false
            fit_width(bool): boolean to determine if the width of the rect should be resized to fit the text, default false,
            fit_height(bool): boolean to determine if the height of the rect should be resized to fit the text, default false
            padding(tuple[int, int, int, int]): the minimum distance allowed between text and edge, default (top=0, right=0, bottom=0, left=0)
        """
        super().__init__(left, top, width, height)
        self.text = text
        self.text_color = text_color
        self.bg_color = bg_color
        self.font = font
        self.horizontal_alignment = horizontal_alignment
        self.vertical_alignment = vertical_alignment
        self.wrap_text = wrap_text
        self.fit_width = fit_width
        self.fit_height = fit_height
        self.padding = padding

    @property
    def text(self) -> str:
        """Get displayed text"""
        return self._text

    @text.setter
    def text(self, value:str) -> None:
        """Set displayed text"""
        type_error = self._type_error("text", value, str)
        if type_error is not None:
            raise TypeError(type_error)
        self._text = value

    @property
    def text_color(self) -> pygame.Color:
        """Get text color"""
        return self._text_color

    @text_color.setter
    def text_color(self, value:pygame.Color) -> None:
        """Set text color"""
        type_error = self._type_error("text_color", value, pygame.Color)
        if type_error is not None:
            raise TypeError(type_error)
        self._text_color = value

    @property
    def bg_color(self) -> pygame.Color:
        """Get background color"""
        return self._bg_color

    @bg_color.setter
    def bg_color(self, value) -> None:
        """Set background color"""
        type_error = self._type_error("bg_color", value, pygame.Color)
        if type_error is not None:
            raise TypeError(type_error)
        self._bg_color = value

    @property
    def font(self) -> pygame.Font:
        """Get text font"""
        return self._font

    @font.setter
    def font(self, value:pygame.Font) -> None:
        """Set text font"""
        type_error = self._type_error("font", value, pygame.font.Font)
        if type_error is not None:
            raise TypeError(type_error)
        self._font = value

    @property
    def vertical_alignment(self) -> str:
        """Get vertical alignment"""
        return self._vertical_alignment

    @vertical_alignment.setter
    def vertical_alignment(self, value: str) -> None:
        """Set vertical alignment"""
        type_error = self._type_error("vertical_alignment", value, str)
        if type_error is not None:
            raise TypeError(type_error)
        elif value not in VERTICAL.values():
            raise ValueError("vertical_alignment must match one of the values in Shared.settings.VERTICAL")
        self._vertical_alignment = value

    @property
    def horizontal_alignment(self) -> str:
        """Get horizontal alignment"""
        return self._horizontal_alignment

    @horizontal_alignment.setter
    def horizontal_alignment(self, value: str) -> None:
        """Set horizontal alignment"""
        type_error = self._type_error("horizontal_alignment", value, str)
        if type_error is not None:
            raise TypeError(type_error)
        elif value not in HORIZONTAL.values():
            raise ValueError("horizontal_alignment must match one of the values in Shared.settings.HORIZONTAL_ALIGNMENT")
        self._horizontal_alignment = value

    @property
    def wrap_text(self) -> bool:
        """Get wrap_text"""
        return self._wrap_text
    
    @wrap_text.setter
    def wrap_text(self, value:bool) -> None:
        """Set wrap_text"""
        type_error = self._type_error("wrap_text", value, bool)
        if type_error is not None:
            raise TypeError(type_error)
        self._wrap_text = value

    @property
    def fit_width(self) -> bool:
        """Get fit_width"""
        return self._fit_width
    
    @fit_width.setter
    def fit_width(self, value:bool) -> None:
        """Set fit_width"""
        type_error = self._type_error("fit_width", value, bool)
        if type_error is not None:
            raise TypeError(type_error)
        self._fit_width = value

    @property
    def fit_height(self) -> bool:
        """Get fit_height"""
        return self._fit_height
    
    @fit_height.setter
    def fit_height(self, value:bool) -> None:
        """Set fit_height"""
        type_error = self._type_error("fit_height", value, bool)
        if type_error is not None:
            raise TypeError(type_error)
        self._fit_height = value

    @property
    def padding(self) -> tuple[int, int, int, int]:
        """Get padding, (top, right, bottom, left)"""
        return self._padding

    @property
    def padding_top(self) -> int:
        """Get padding on top"""
        return self._padding[0]

    @property
    def padding_right(self) -> int:
        """Get padding on right"""
        return self._padding[1]

    @property
    def padding_bottom(self) -> int:
        """Get padding on bottom"""
        return self._padding[2]

    @property
    def padding_left(self) -> int:
        """Get padding on left"""
        return self._padding[3]
    
    @padding.setter
    def padding(self, value) -> None:
        """Set padding, (top, right, bottom, left)"""
        type_error = self._type_error("padding", value, tuple, 4)
        if type_error is not None:
            raise TypeError(type_error)
        self._padding = value

    @padding_top.setter
    def padding_top(self, value) -> None:
        """Set padding on top"""
        type_error = self._type_error("padding_top", value, int)
        if type_error is not None:
            raise TypeError(type_error)
        self._padding = (value, self._padding[1], self._padding[2], self._padding[3])

    @padding_right.setter
    def padding_right(self, value) -> None:
        """Set padding on right"""
        type_error = self._type_error("padding_right", value, int)
        if type_error is not None:
            raise TypeError(type_error)
        self._padding = (self._padding[0], value, self._padding[2], self._padding[3])

    @padding_bottom.setter
    def padding_bottom(self, value) -> None:
        """Set padding on bottom"""
        type_error = self._type_error("padding_bottom", value, int)
        if type_error is not None:
            raise TypeError(type_error)
        self._padding = (self._padding[0], self._padding[1], value, self._padding[3])

    @padding_left.setter
    def padding_left(self, value) -> None:
        """Set padding on left"""
        type_error = self._type_error("padding_left", value, int)
        if type_error is not None:
            raise TypeError(type_error)
        self._padding = (self._padding[0], self._padding[1], self._padding[2], value)
    
    def _type_error(self, property_name, value, expected_type, expected_length=None) -> str | None:
        """Internal method to validate the new fields of the extension"""
        if not isinstance(value, expected_type):
            return f"{property_name} must be {expected_type.__name__}, not {type(value).__name__}"

        if expected_length is not None:
            if len(value) != expected_length:
                return f"{property_name} must have length {expected_length}"
            if not all(isinstance(item, int) for item in value):
                return f"{property_name} must contain only integers"
                
        return None

    @property
    def text_area(self) -> pygame.Rect:
        """Get the text_area rect"""
        top, right, bottom, left = self.padding
        return pygame.Rect(
            self.left + left,
            self.top + top,
            max(0, self.width - left - right),
            max(0, self.height - top - bottom)
        )

    @property
    def text_lines(self) -> list[str]:
        """
        Get a list of text lines
        
        Returns a list with one text line if wrap_text = False,
        Else returns a list of text lines calculated such that each fit the text_area

        """
        if not self.wrap_text:
            return [self.text]

        max_width = self.text_area.width
        text_lines = []
        current = ""

        for word in self.text.split():
            if current == "":
                next = word
            else:
                next = current + " " + word

            if self.font.size(next)[0] <= max_width:
                current = next
            else:
                if current:
                    text_lines.append(current)
                current = word

        if current != "":
            text_lines.append(current)

        if len(text_lines) == 0:
            return [""]
        
        return text_lines

    def _setup_text_lines(self) -> list[str]:
        """
        Inner helper function for TextRect.draw to setup and get text_lines
        """
        text_lines = self.text_lines
        widest_line = max((self.font.size(line)[0] for line in text_lines), default=0)
        line_height = len(text_lines) * self.font.get_linesize()

        if self.fit_width and self.wrap_text:
            self.width = widest_line + self.padding_left + self.padding_right
        elif self.fit_width and not self.wrap_text:
            self.width = self.font.size(text_lines[0])[0] + self.padding_left + self.padding_right

        if self.fit_height:
            self.height = line_height + self.padding_top + self.padding_bottom

        return text_lines

    def text_position(
            self,
            text_surface: pygame.Surface
            ) -> tuple[int, int]:
        """
        Positioning of the text inside the rect
        
        Args:
            text_surface(pygame.Surface): the surface to draw the text on
        """

        area = self.text_area
        text_width = text_surface.get_width()
        text_height = text_surface.get_height()

        if self.horizontal_alignment == HORIZONTAL[LEFT]:
            x = area.left
        elif self.horizontal_alignment == HORIZONTAL[CENTER]:
            x = area.centerx - text_width // 2
        elif self.horizontal_alignment == HORIZONTAL[RIGHT]:
            x = area.right - text_width
        else:
            raise ValueError(f"horizontal must be '{HORIZONTAL[LEFT]}', '{HORIZONTAL[CENTER]}', or '{HORIZONTAL[RIGHT]}'")

        if self.vertical_alignment == VERTICAL[TOP]:
            y = area.top
        elif self.vertical_alignment == VERTICAL[CENTER]:
            y = area.centery - text_height // 2
        elif self.vertical_alignment == VERTICAL[BOTTOM]:
            y = area.bottom - text_height
        else:
            raise ValueError(f"vertical must be '{VERTICAL[TOP]}', '{VERTICAL[CENTER]}', or '{VERTICAL[BOTTOM]}'")
            
        return (x, y)

    def draw(self, surface: pygame.Surface) -> None:
        """
        Draw the background, then the text inside it
        
        Checks the class booleans for wrapping and resizing

        Args:
            surface(pygame.Surface): the surface to draw the textrect on
        """
        text_lines = self._setup_text_lines()

        # Draw the background rect if the alpha is greater than 0 (transparent)
        if self.bg_color.a > 0:
            pygame.draw.rect(surface, self.bg_color, self, border_radius = 8)

        line_height = self.font.get_linesize()
        line_surfaces = [self.font.render(line, True, self.text_color) for line in text_lines]

        text_rect_width = max((surface.get_width() for surface in line_surfaces), default=0)
        text_rect_height = len(text_lines) * line_height
        text_rect = pygame.Surface((text_rect_width, text_rect_height), pygame.SRCALPHA)

        for i, line_surface in enumerate(line_surfaces):
            text_rect.blit(line_surface, (0, i * line_height))

        position = self.text_position(text_rect)
        surface.blit(text_rect, position)

    def draw_text_in(
        surface: pygame.Surface,
        rect: pygame.Rect,
        text: str,
        font: pygame.font.Font,
        text_color: pygame.Color | tuple,
        bg_color: pygame.Color | tuple,
        horizontal: str | None = None,
        vertical: str | None = None,
    ) -> None:
        """
        DO NOT USE

        Incorrect workaround implementation of class
        """
        TextRect(
            left=rect.left,
            top=rect.top,
            width=rect.width,
            height=rect.height,
            text=text,
            text_color=pygame.Color(text_color),
            bg_color=pygame.Color(bg_color),
            font=font,
            horizontal_alignment=horizontal or HORIZONTAL[CENTER],
            vertical_alignment=vertical or VERTICAL[CENTER],
        ).draw(surface)

    def draw_centered_text(
        surface: pygame.Surface,
        center: tuple[int, int],
        text: str,
        font: pygame.font.Font,
        text_color: pygame.Color | tuple,
        bg_color: pygame.Color | tuple = (0, 0, 0, 0),
    ) -> None:
        """
        DO NOT USE

        Incorrect workaround implementation of class
        """        
        w, h = font.size(text)
        rect = pygame.Rect(center[0] - w // 2, center[1] - h // 2, w, h)
        TextRect.draw_text_in(surface, rect, text, font, text_color, bg_color)