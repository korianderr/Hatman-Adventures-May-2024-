import pygame, sys, os
from pygame.locals import QUIT

from bullet import Bullet

#####  ENEMY CLASS #####
class Enemy(pygame.sprite.Sprite):
  #  initialisation function
  def __init__(self, width, height, x, y, colour, bullets, score):
    super().__init__()
    self.image = pygame.Surface([width, height])
    self.image.fill(colour)
    self.image = pygame.image.load("images/in game/enemy.png")
    self.image = pygame.transform.scale(self.image, (width, height))
    self.rect = self.image.get_rect()
    self.rect.topleft = [x, y]
    self.pos = [x, y]
    
    self.shoot_cooldown = 0
    self.shoot = False
    self.direction = " "
    self.bullets = bullets

    self.score = score

    self.health = 1

  #  shoot
  def shoot_bullet(self, attacker):    
    if self.shoot_cooldown > 120: #  after ~2 seconds
      if attacker.pos.y < self.rect.y + 15 and attacker.pos.y > self.rect.y - 15: #  if within 30 pixels
        self.shoot = True 
        if attacker.pos.x < self.pos[0]:
          self.direction = "left" #  to the left of enemy
        elif attacker.pos.x > self.pos[0]:
          self.direction = "right" #  to the right of enemy

      if self.shoot:
        self.create_bullet()

    else:
      if self.shoot_cooldown < 122:
        self.shoot_cooldown += 1

  def create_bullet(self):
    #  create new bullet
    newBullet = Bullet(14, 14, self.rect.x, self.rect.y, (0,0,0), self, self.direction, self.score)
    self.bullets.add(newBullet)
    #  reset shoot variables
    self.shoot = False
    self.shoot_cooldown = 0

  def take_damage(self, attack_rect):
    collision = pygame.sprite.collide_rect(self, attack_rect)
    if collision:
      self.health -= 1

    if self.health == 0:
      self.kill()
      self.score.add_score(150)

    attack_rect.kill()