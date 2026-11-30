import pygame

class Ducks (pygame.sprite.Sprite):
    def __init__(self, x, y, speed, img="assets/bomb.png", scale = (100,100)):
        '''
        Initializes the bomb object.
        Args:
            x (int): The initial x-coordinate of the bomb.
            y (int): The initial y-coordinate of the bomb.
            speed (int): The falling speed of the bomb.
            img (str): The file path to the bomb image.
            scale (tuple): The desired width and height to scale the bomb image.
        '''
        super().__init__()
        self.x = x
        self.y = y
        self.speed = speed
        self.image = pygame.image.load(img).convert_alpha()
        self.image = pygame.transform.scale(self.image, scale)
        self.rect = self.image.get_rect(center=(x, y)) 

    def update(self):
        '''
        Updates the bomb's position by moving it downwards based on its speed.
        Args:
            None
        '''
        self.y += self.speed
        self.rect.topleft = (self.x, self.y)
    
    def is_clicked(self, mouse_pos):
        '''
        Checks if the bomb has been clicked based on the mouse position.
        Args:
            mouse_pos (tuple): The (x, y) position of the mouse click.
            Returns:
            (bool): True if the bomb is clicked, False otherwise.
        '''
        return self.rect.collidepoint(mouse_pos)