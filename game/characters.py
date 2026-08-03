import pygame, sys, os
from pygame.locals import QUIT

from attack_rect import AttackRect

#####   character parent class  
class Character(pygame.sprite.Sprite):
  #  initialisation function
  def __init__(self, width, height, x, y, colour, jump_key, right_key, left_key, switch_key, skill_key): 
    super().__init__()
    self.image = pygame.Surface([width, height])
    self.image.fill(colour)
    self.image = pygame.image.load("images/man/idleMan_wall.png")
    self.image = pygame.transform.scale(self.image, (width, height))

    self.rect = self.image.get_rect()
    self.height = height
    self.width = width

    self.health = 4
    self.state = "idle"
    self.run_counter = 0

    #  movement
    vector = pygame.math.Vector2
    self.pos = vector(x, y)
    self.vel = vector(0, 0)
    self.acc = vector(0, 0)
    self.jump = False

    #  new position
    self.dy = 0
    self.dx = 0

    #  character cycler
    self.cycler_index = 0
    self.skill_cooldown = 0
    self.switch_cooldown = 0

    #  keys
    self.jump_key = jump_key
    self.left_key = left_key
    self.right_key = right_key
    self.switch_key = switch_key
    self.skill_key = skill_key

  #  switch key for specific function
  def switch_control(self, newKey):
    if newKey == "up":
      self.jump_key = "up_button"
    elif newKey == "w":
      self.jump_key = "w_button"
    elif newKey == "left":
      self.left_key = "left_button"
    elif newKey == "a":
      self.left_key = "a_button"
    elif newKey == "right":
      self.right_key = "right_button"
    elif newKey == "d":
      self.right_key = "d_button"
    elif newKey == "z":
      self.switch_key = "z_button"
    elif newKey == "q":
      self.switch_key = "q_button"
    elif newKey == "x":
      self.skill_key = "x_button"
    elif newKey == "e":
      self.skill_key = "e_button"

  
  #  handle movement
  def move_update(self, characters):
    #  change velocity and position
    self.pos.x += self.dx
    self.pos.y += self.dy
    self.rect.topleft = self.pos

    self.state = "idle"

    userInput = pygame.key.get_pressed()
    #  accelerate right
    if userInput[pygame.K_RIGHT] and self.right_key == "right_button" or userInput[pygame.K_d] and self.right_key == "d_button":
      self.acc.x = 0.4
      self.state = "running right"
    #  accelerate left
    if userInput[pygame.K_LEFT] and self.left_key == "left_button" or userInput[pygame.K_a] and self.left_key == "a_button":
      self.acc.x = -0.4
      self.state = "running left"
    #  jump
    if (userInput[pygame.K_UP] and self.jump_key == "up_button" or userInput[pygame.K_w] and self.jump_key == "w_button") and self.jump:
      self.vel.y = -10
    #  character switch
    if userInput[pygame.K_z] and self.switch_key == "z_button" or userInput[pygame.K_q] and self.switch_key == "q_button":
      self.character_cycler()
    #  character skill
    if userInput[pygame.K_x] and self.skill_key == "x_button" or userInput[pygame.K_e] and self.skill_key == "e_button":
      for character in characters:
        character.character_skill()


    self.vel += self.acc #  add gravity and horizontal acceleration
    self.vel.x = max(-4, min(4, self.vel.x))  #  limits for velocity
    self.vel.y = max(-10, min(10, self.vel.y))

    self.acc.x = 0  #  reset for key release
    self.vel.x = self.vel.x * 0.9  #  friction
    self.acc.y = 0.4 #  gravity

    self.dx = self.vel.x #  next change in x
    self.dy = self.vel.y #  next change in y

    self.jump = False #  player cannot jump if not grounded

    if self.skill_cooldown < 70: #  max skill cooldown
      self.skill_cooldown += 1 #  increase the cooldown by 60 every second
    if self.switch_cooldown < 30: #  max switch cooldown
      self.switch_cooldown += 1 #  increase the cooldown by 60 every second


  #  handle collisions
  def collide(self, collisionRects): 
    for collisionRect in collisionRects:
      #  create next frame rectangles
      nextRect_x = self.rect.copy() 
      nextRect_x.x += self.dx  #  move new rect by change in x

      nextRect_y = self.rect.copy()
      nextRect_y.y += self.dy  #  move new rect by change in y

      #   x direction collisions
      if collisionRect.rect.colliderect(nextRect_x):
        if self.dx > 0: #  right
            self.rect.right = collisionRect.rect.left
        elif self.dx < 0: #  left
            self.rect.left = collisionRect.rect.right

        self.pos.x = self.rect.left #  update pos x
        self.dx = 0 #  stop movement
        self.vel.x = 0


      #  y direction collisions
      elif collisionRect.rect.colliderect(nextRect_y):
        #  top collision
        if self.dy > 0: 
          self.rect.bottom = collisionRect.rect.top
          self.jump = True 
        #  bottom collision
        elif self.dy < 0: 
          self.rect.top = collisionRect.rect.bottom

        self.pos.y = self.rect.bottom - self.height
        self.dy = 0
        self.vel.y = 0

  def character_cycler(self): 
    if self.switch_cooldown > 20:
      if self.cycler_index != 2: #  if not at the end
        self.cycler_index += 1 #  increment
      else: #  if at the end
        self.cycler_index = 0 #  set to start
      self.switch_cooldown = 0

  def character_skill(self): #  skill function blueprint
    pass

  def health_update(self, currentMode):
    #  trigger game over game mode if health is 0
    if self.health == 0:
      currentMode = "gameOver"
      return currentMode

  def image_update(self):
    # change image based on state
    if self.state == "idle":
      if self.cycler_index == 0:
        self.image = pygame.image.load("images/man/idleMan_wall.png")
      elif self.cycler_index == 1:
        self.image = pygame.image.load("images/man/idleMan_attack.png")
      else:
        self.image = pygame.image.load("images/man/idleMan_heal.png")
      self.run_counter = 0
    elif self.state == "running left" or self.state == "running right":
      # increase time
      if self.run_counter < 21:
        self.run_counter += 1
      else:
        self.run_counter = 0

      # cycle through images
      if self.run_counter <= 3:
        if self.cycler_index == 0:
          self.image = pygame.image.load("images/man/man_wall.png")
        elif self.cycler_index == 1:
          self.image = pygame.image.load("images/man/man_attack.png")
        else:
          self.image = pygame.image.load("images/man/man_heal.png")
      elif self.run_counter <= 6:
        if self.cycler_index == 0:
          self.image = pygame.image.load("images/man/man2_wall.png")
        elif self.cycler_index == 1:
          self.image = pygame.image.load("images/man/man2_attack.png")
        else:
          self.image = pygame.image.load("images/man/man2_heal.png")
      elif self.run_counter <= 9:
        if self.cycler_index == 0:
          self.image = pygame.image.load("images/man/man3_wall.png")
        elif self.cycler_index == 1:
          self.image = pygame.image.load("images/man/man3_attack.png")
        else:
          self.image = pygame.image.load("images/man/man3_heal.png")
      elif self.run_counter <= 12:
        if self.cycler_index == 0:
          self.image = pygame.image.load("images/man/man4_wall.png")
        elif self.cycler_index == 1:
          self.image = pygame.image.load("images/man/man4_attack.png")
        else:
          self.image = pygame.image.load("images/man/man4_heal.png")
      elif self.run_counter <= 15:
        if self.cycler_index == 0:
          self.image = pygame.image.load("images/man/man5_wall.png")
        elif self.cycler_index == 1:
          self.image = pygame.image.load("images/man/man5_attack.png")
        else:
          self.image = pygame.image.load("images/man/man5_heal.png")
      elif self.run_counter <= 18:
        if self.cycler_index == 0:
          self.image = pygame.image.load("images/man/man6_wall.png")
        elif self.cycler_index == 1:
          self.image = pygame.image.load("images/man/man6_attack.png")
        else:
          self.image = pygame.image.load("images/man/man6_heal.png")
      else:
        if self.cycler_index == 0:
          self.image = pygame.image.load("images/man/man7_wall.png")
        elif self.cycler_index == 1:
          self.image = pygame.image.load("images/man/man7_attack.png")
        else:
          self.image = pygame.image.load("images/man/man7_heal.png")

      if self.state == "running left":
        self.image = pygame.transform.flip(self.image, True, False)

    # update image size
    self.image = pygame.transform.scale(self.image, (self.width, self.height))


#####  CHARACTER CLASSES ##### 

#####  wall breaking Character
class WallBreaker(Character):
  def __init__(self, width, height, x, y, colour, attackRects, walls, jump_key, left_key, right_key, switch_key, skill_key):
    super().__init__(width, height, x, y, colour, jump_key, left_key, right_key, switch_key, skill_key)
    self.attackRects = attackRects
    self.walls = walls

  def character_skill(self):
    if self.cycler_index == 0 and self.skill_cooldown > 60:
      attackRect = AttackRect(40, 20, self.rect.centerx, self.rect.centery) 
      self.attackRects.add(attackRect) #  create a new attack rect
      self.skill_cooldown = 0 #  reset skill cooldown
      for wall in self.walls:
        wall.destroy(attackRect) #  check each wall for hit 

#####  attack character
class Attacker(Character):
  def __init__(self, width, height, x, y, colour, attackRects, enemies, jump_key, left_key, right_key, switch_key, skill_key):
    super().__init__(width, height, x, y, colour, jump_key, left_key, right_key, switch_key, skill_key) 
    self.attackRects = attackRects
    self.enemies = enemies

  def character_skill(self):
    if self.cycler_index == 1 and self.skill_cooldown > 60:
      attackRect = AttackRect(40, 20, self.rect.centerx, self.rect.centery)
      self.attackRects.add(attackRect) #  create a new attack rect
      self.skill_cooldown = 0 #  reset skill cooldown
      for enemy in self.enemies:
        enemy.take_damage(attackRect) #  check each enemy for attack with new attack rect

#####  healer character
class Healer(Character):
  def __init__(self, width, height, x, y, colour, characters, jump_key, left_key, right_key, switch_key, skill_key):
    super().__init__(width, height, x, y, colour, jump_key, left_key, right_key, switch_key, skill_key)
    self.skillUsed = False
    self.characters = characters

  def character_skill(self):
    if self.cycler_index == 2 and self.skillUsed == False: #  if the skill has not been used
      for character in self.characters: #  increase each characters health by 1
        if character.health < 4: #  if they do not have maximum health
          character.health += 1 
          self.skillUsed = True 