import pygame, sys, os
from pygame.locals import QUIT

#  importing classes
from game_modes import GameModes
from initialiser import GameInitialiser


game_initialiser = GameInitialiser()
game_modes = GameModes(game_initialiser)

game_initialiser.login_init()

while True:
    game_initialiser.screen.fill((255,255,255))

    if game_modes.currentMode == "level1" or game_modes.currentMode == "level2" or game_modes.currentMode == "level3":
      game_modes.ingame()
    elif game_modes.currentMode == "levelComplete":
      game_modes.level_complete()
    elif game_modes.currentMode == "gameOver":
      game_modes.game_over()
    elif game_modes.currentMode == "mainMenu":
      game_modes.main_menu()
    elif game_modes.currentMode == "levelSelection":
      game_modes.level_selection()
    elif game_modes.currentMode == "login":
      game_modes.login()
    elif game_modes.currentMode == "leaderboards":
      game_modes.leaderboards()
  
    #####  EVENT HANDLING  #####

    #  force exit game
    for event in pygame.event.get():
      if event.type == QUIT:
        pygame.quit()
        sys.exit()

    game_initialiser.clock.tick(game_initialiser.fps)
    pygame.display.update()