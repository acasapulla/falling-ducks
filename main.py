import pygame
from src import controller

def main():
    pygame.init()
    game_controller = controller.Controller()
    game_controller.mainloop()
    

if __name__ == '__main__':
    main()
