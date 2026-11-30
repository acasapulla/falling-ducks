import pygame

class Button:
    def __init__(self, x, y, w, h, text, color, hover_color, action=None):
        '''
        Initializes a button object.
        Args:
            x (int): The x-coordinate of the button's top-left corner.
            y (int): The y-coordinate of the button's top-left corner.
            w (int): The width of the button.
            h (int): The height of the button.
            text (str): The text displayed on the button.
            color (tuple): The RGB color of the button.
            hover_color (tuple): The RGB color of the button when hovered over.
            action (function): The function to call when the button is clicked.
        '''
        self.rect = pygame.Rect(x, y, w, h)
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.action = action
        self.font = pygame.font.SysFont(None, 50)

    def draw(self, screen):
        '''
        Draws the button on the given screen.
        Args:
            screen (pygame.Surface): The surface to draw the button on.
        '''
        mouse_pos = pygame.mouse.get_pos()
        current_color = self.hover_color if self.rect.collidepoint(mouse_pos) else self.color
        pygame.draw.rect(screen, current_color, self.rect)

        text_surf = self.font.render(self.text, True, (0, 0, 0))
        text_rect = text_surf.get_rect(center=self.rect.center)
        screen.blit(text_surf, text_rect)

    def handle_event(self, event):
        '''
        Handles a Pygame event for the button.
        Args:
            event (pygame.event.Event): The event to handle.
        '''
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                if self.action:
                    self.action()