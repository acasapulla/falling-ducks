import pygame

class Clouds:
    def __init__(self, x, y, img="assets/clouds.png"):
        '''
        Initializes the cloud object.
        Args:
            x (int): The initial x-coordinate of the cloud.
            y (int): The initial y-coordinate of the cloud.
            img (str): The file path to the cloud image.
        '''
        # Load the image properly
        loaded_image = pygame.image.load(img).convert_alpha() 
        self.image = pygame.transform.scale(loaded_image, (500,200))

        self.x = x
        self.y = y
        self.rect = self.image.get_rect(center=(x, y))

    def draw(self, screen):
        '''
        Draws the cloud on the given screen.
        Args:
            screen (pygame.Surface): The surface to draw the cloud on.
        '''
        screen.blit(self.image, self.rect)
