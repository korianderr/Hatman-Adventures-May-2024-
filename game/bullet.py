import pygame, sys, os
from pygame.locals import QUIT


#####   BULLET CLASS  #####
class Bullet(pygame.sprite.Sprite):
  #  initialisation function
  def __init__(self, width, height, x, y, colour, enemy, direction, score):
    super().__init__()
    self.image = pygame.Surface([width, height])
    self.image.fill(colour)
    self.rect = self.image.get_rect()
    self.rect.topleft = [x, y]

    self.enemy = enemy #  which enemy fired
    self.direction = direction #  left or right
    self.score = score #  score

  def check_hit(self, characters):
    player_collision = pygame.sprite.spritecollide(self, characters, False)
    if player_collision:
      return True

  def update(self, bullet, bullets, characters, platforms):
    player_collision = pygame.sprite.spritecollide(self, characters, False)
    wall_collision = pygame.sprite.spritecollide(self, platforms, False)

    if player_collision or wall_collision:
      #  delete bullet if any collisions
      if player_collision: #  specifically player collision
        if self.score.score >= 50:
          self.score.add_score(-50)
        else:
          self.score.score = 0
        for character in characters:
          character.health -= 1 #  decrease all health
          
      bullets.remove(bullet)
      self.kill()
    else:
      if self.enemy.direction == "left":
        bullet.rect.x -= 6 #  move bullet left
      elif self.enemy.direction == "right":
        bullet.rect.x += 6 #  move bullet right