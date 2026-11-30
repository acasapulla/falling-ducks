import pygame

class Ground:
    def __init__(self, x, y, img="assets/ground.png"):
        '''
        Initializes the ground object.
        Args:
            x (int): The initial x-coordinate of the ground.
            y (int): The initial y-coordinate of the ground.
            img (str): The file path to the ground image.
        '''
        self.x = x
        self.y = y
        # Load the image as a Pygame surface
        screen_width = pygame.display.get_surface().get_width()
        screen_height = pygame.display.get_surface().get_height() // 6
        # Fill the width of the screen
        self.image = pygame.transform.scale(pygame.image.load(img).convert_alpha(),(screen_width, screen_height))

        self.rect = self.image.get_rect(midbottom=(x, y))  # position the rect's bottom at y

    def draw(self, screen):
        '''
        Draws the ground on the given screen.
        Args:
            screen (pygame.Surface): The surface to draw the ground on.
        '''
        screen.blit(self.image, self.rect)
