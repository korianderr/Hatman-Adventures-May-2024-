import pygame, sys, os
from pygame.locals import QUIT

class AttackRect(pygame.sprite.Sprite):
  def __init__(self, width, height, x, y):
    super().__init__()
    self.image = pygame.Surface([width, height])
    self.rect = self.image.get_rect()
    self.rect.center = [x, y]