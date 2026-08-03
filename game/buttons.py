import pygame, sys, os
from pygame.locals import QUIT

class Button(pygame.sprite.Sprite):
  def __init__(self, x, y, width, height, normalImage, hoverImage):
    super().__init__()
    self.image = pygame.Surface((width, height))
    self.rect = self.image.get_rect()
    self.rect.topleft = [x, y]

    self.normalImage = normalImage
    self.hoverImage = hoverImage

    self.pressed = False
    self.cooldown = 0

  def update(self):
    if self.cooldown < 32: # increase cooldown counter to a maximum
      self.cooldown += 1
    position = pygame.mouse.get_pos()
    click = pygame.mouse.get_pressed()[0]
    if self.rect.collidepoint(position): #  if mouse hovering over button
      self.image = self.hoverImage
      if click and self.cooldown > 30: #  if mouse is clicked
        self.pressed = True #  call the function of this button
    else:
      self.image = self.normalImage

  def check_pressed(self):
    if self.pressed:
      return True
      self.pressed = False

class ControlsButton(Button):
  def __init__(self, x, y, width, height, image1, image2, button1, button2):
    super().__init__(x, y, width, height, image1, image1)

    self.img1 = image1
    self.img2 = image2
    self.image = self.img1
    self.index = 1

    self.width = width
    self.height = height

    self.cooldown = 0

    self.button1 = button1
    self.button2 = button2
    self.currentKey = button1

  def update(self):
    if self.cooldown < 16:
      self.cooldown += 1
    position = pygame.mouse.get_pos()
    click = pygame.mouse.get_pressed()[0]
    if self.rect.collidepoint(position): #  if mouse hovering over button
      if click and self.cooldown > 15: #  if mouse is clicked
        self.update_image()
        self.cooldown = 0
        self.pressed = True
  
  def update_image(self):
    #  update index based on how many buttons there are and change the image
    if self.index < 1:
      self.index += 1
      self.image = self.img1
      self.currentKey = self.button1
    else:
      self.index = 0
      self.image = self.img2
      self.currentKey = self.button2

    self.image = pygame.transform.scale(self.image, (self.width, self.height))

class InputBox(Button):
  def __init__(self, x, y, width, height):
    super().__init__(x, y, width, height, -1, -1)
    self.input_active = False
    self.input_finished = False
    self.font = pygame.font.Font("Minecraft.ttf", 45)
    self.image.fill((255, 255, 255))

    self.text = ""
    self.text_surface = self.font.render(self.text, True, (0, 0, 0))

  def update(self):
    mouse_pos = pygame.mouse.get_pos()
    mouse_click = pygame.mouse.get_pressed()[0]

    # if the mouse has clicked the box, allow text input
    if self.rect.collidepoint(mouse_pos):
      if mouse_click:
        self.input_active = True

    # if the mouse has clicked outside the box, do not allow text input
    else:
      if mouse_click:
        self.input_active = False

    if self.input_active:
      for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
          #  remove a letter if backspace is pressed
          if event.key == pygame.K_BACKSPACE:
            self.text = self.text[:-1]
          else:
            #  add input letter if space in input box
            if self.text_surface.get_rect().width < 500:
              self.text += str(event.unicode)

          self.text_surface = self.font.render(self.text, True, (0, 0, 0))