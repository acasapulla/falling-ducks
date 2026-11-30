import pygame
import random
from src import ducks, ground, clouds, bombs, button

class Controller:
  
  def __init__(self):
    '''
    Initializes the game controller.
    Sets up the Pygame, game state, buttons, and game objects.
    '''
    # Pygame Setup
    pygame.init()
    self.screen = pygame.display.set_mode()
    self.background = pygame.Surface(pygame.display.get_window_size())
    pygame.display.set_caption("Falling Ducks Game")
    self.clock = pygame.time.Clock()
    self.width, self.height = self.screen.get_size()
    self.font = pygame.font.Font(None, 64)

    #Basic Stats
    self.score = 0
    self.lives = 3

    # Game state
    self.state = "menu"

    # Buttons
    self.start_button = button.Button(
      x=self.width//2 - 100,
      y=self.height//2 - 50,
      w=200,
      h=100,
      text="Start Game",
      color=(100, 200, 100),
      hover_color=(150, 255, 150),
      action=lambda: setattr(self, 'state', 'game')
      )

    self.restart_button = button.Button(
      x=self.width//2 - 100,
      y=self.height//2 - 50,
      w=200,
      h=100,
      text="Restart",
      color=(100, 200, 200),
      hover_color=(150, 255, 255),
      action=lambda: setattr(self, 'state', 'game')
      )

    self.quit_button = button.Button(
      x=self.width//2 - 100,
      y=self.height//2 + 70,
      w=200,
      h=100,
      text="Quit",
      color=(200, 100, 100),
      hover_color=(255, 150, 150),
      action=lambda: setattr(self, 'state', 'exit')
      )
    
    ## OBJECTS

    self.cloud1 = clouds.Clouds(300, 150)
    self.cloud2 = clouds.Clouds(1000, 200)

    self.duck_group = pygame.sprite.Group()
    self.duck_timer = 0
    
    self.bomb_group = pygame.sprite.Group()
    self.bomb_timer = 0

    self.ground = ground.Ground(
    x=self.width // 2,       # horizontal center
    y=self.height            # bottom of the screen 
    )


  def mainloop(self):
    '''
    Main game loop that handles events, and state logic.
    '''
    running = True
    while running:
      # --- EVENT HANDLING ---
      for event in pygame.event.get():
        if event.type == pygame.QUIT:
          running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
          mouse_pos = event.pos
          for duck in self.duck_group:
            if duck.is_clicked(mouse_pos):
              self.duck_group.remove(duck)
              self.score += 1
              break
        if event.type == pygame.MOUSEBUTTONDOWN:
          mouse_pos = event.pos
          for bomb in self.bomb_group:
            if bomb.is_clicked(mouse_pos):
              self.bomb_group.remove(bomb)
              self.lives -= 1
              break
        if event.type == pygame.MOUSEBUTTONDOWN:
          mouse_pos = event.pos
          if self.state == "gameover":
            if self.restart_button.rect.collidepoint(mouse_pos):
              self.state = "game"
              self.lives = 3
              self.score = 0
            if self.quit_button.rect.collidepoint(mouse_pos):
              self.state = "exit"
          
      # Handle buttons per state
      if self.state == "menu":
        self.start_button.handle_event(event)
      elif self.state == "gameover":
        self.restart_button.handle_event(event)
        self.quit_button.handle_event(event)

      # --- STATE LOGIC ---
      if self.state == "menu":
        self.menuloop()
      elif self.state == "game":
        self.gameloop()
      elif self.state == "gameover":
        self.gameoverloop()
      elif self.state == "exit":  # clean exit if quit button clicked
        running = False

      #Hitting Ground
      for duck in self.duck_group:
        if duck.rect.colliderect(self.ground.rect):
          self.duck_group.remove(duck)
          self.lives -= 1
      for bomb in self.bomb_group:
        if bomb.rect.colliderect(self.ground.rect):
          self.bomb_group.remove(bomb)
      
       

    pygame.quit()

  
  ### SCREEN LOOPS ###
  def menuloop(self):
    '''
    Intializes the menu screen.
    '''
    self.background.fill("skyblue")
    self.screen.blit(self.background, (0, 0))
    self.start_button.draw(self.screen)
    self.name_text = self.font.render("Falling Ducks Game", True, (0, 0, 0))
    self.screen.blit(self.name_text, (self.width//2 - self.name_text.get_width()//2, self.height//2 - 150))
    pygame.display.flip()

  def gameloop(self):
    '''
    Intializes Main game loop where the game is played.
    '''
    self.background.fill("skyblue")
    self.screen.blit(self.background, (0, 0))

    self.ground.draw(self.screen)

    self.cloud1.draw(self.screen)
    self.cloud2.draw(self.screen)

    self.duck_timer += 3
    if self.duck_timer >= 120:
      random_x = random.randint(0, 1300)
      speed = random.randint(2, 6)
      new_duck = ducks.Ducks(random_x, -50, speed)
      self.duck_group.add(new_duck)
      self.duck_timer = 0  
    self.duck_group.update()
    self.duck_group.draw(self.screen)

    self.bomb_timer += 1
    if self.bomb_timer >= random.randint(150,200):
      random_x = random.randint(0, 1300)
      speed = random.randint(2, 5)
      new_bomb = bombs.Ducks(random_x, -50, speed)
      self.bomb_group.add(new_bomb)
      self.bomb_timer = 0
    self.bomb_group.update()
    self.bomb_group.draw(self.screen)

    # DRAW LIVES
    lives_text = self.font.render(f"Lives: {self.lives}", True, (0, 0, 0))
    self.screen.blit(lives_text, (10, 10))

    # DRAW SCORE
    score_text = self.font.render(f"Score: {self.score}", True, (0, 0, 0))
    self.screen.blit(score_text, (800,10))

    pygame.display.flip()

    if self.lives <= 0:
      self.state = "gameover"
    
  def gameoverloop(self):
    '''
    Intializes Game Over screen.
    '''
    final_score = self.score
    self.background.fill("red")
    score_text = self.font.render(f"Your Final Score: {final_score}", True, (0, 0, 0))
    self.background.blit(score_text, (self.width//2 - score_text.get_width()//2, self.height//2 - 100))
    gameover_text = self.font.render("Game Over!", True, (0, 0, 0))
    self.background.blit(gameover_text, (self.width//2 - gameover_text.get_width()//2, self.height//2 - 150))
    self.screen.blit(self.background, (0, 0))
    self.restart_button.draw(self.screen)
    self.quit_button.draw(self.screen)
    pygame.display.flip()

    self.lives = 3
    self.duck_group.empty()
    self.bomb_group.empty()
