import pygame, sys, os
from pygame.locals import QUIT


#####  door class
class Door(pygame.sprite.Sprite):
  #  initialise function
  def __init__(self, width, height, x, y):
    super().__init__()
    self.image = pygame.image.load("images/in game/door.png")
    self.image = pygame.transform.scale(self.image, (width, height))
    self.rect = self.image.get_rect()
    self.rect.bottomleft = [x, y]

  def end_level(self, characters, currentMode):
    collision = pygame.sprite.spritecollide(self, characters, True)
    if collision:
      currentMode = "levelComplete" #  change it to levelComplete
      return currentMode