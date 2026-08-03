import pygame, sys, os
from pygame.locals import QUIT

#####  platform parent class
class Platform(pygame.sprite.Sprite):
  #  initialisation function
  def __init__(self, width, height, x, y, colour):
    super().__init__()
    self.image = pygame.Surface([width, height])
    self.image.fill(colour)
    self.rect = self.image.get_rect()
    self.rect.topleft = [x, y]

#####  floor child class
class Floor(Platform):
  #  initialisation function
  def __init__(self, width, height, x, y, colour):
    super().__init__(width, height, x, y, colour)
    self.image = pygame.image.load("images/in game/floor.png")
    self.image = pygame.transform.scale(self.image, (width, height))

#####  wall child class
class Wall(Platform):
  def __init__(self, width, height, x, y, colour, score):
    super().__init__(width, height, x, y, colour) #  call attributes of platform
    self.image = pygame.image.load("images/in game/wall.png")
    self.image = pygame.transform.scale(self.image, (width, height))

    self.score = score

  def destroy(self, attack_rect): #  check if hit
    collision = pygame.sprite.collide_rect(self, attack_rect)
    if collision: #  if hit
      self.kill() #  remove platform
      self.score.add_score(100)
    attack_rect.kill() #  remove attack rect