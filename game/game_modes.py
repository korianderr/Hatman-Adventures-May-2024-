import pygame, sys, os
from pygame.locals import QUIT


class GameModes():
  #  initialisation function
  def __init__(self, game_initialiser):
    self.gameMode_level1 = "level1"
    self.gameMode_level2 = "level2"
    self.gameMode_level3 = "level3"
    self.gameMode_levelComplete = "levelComplete"
    self.gameMode_gameOver = "gameOver"
    self.gameMode_mainMenu = "mainMenu"
    self.gameMode_levelSelection = "levelSelection"
    self.gameMode_login = "login"
    self.gameMode_leaderboards = "leaderboards"

    self.currentMode = self.gameMode_login
    self.currentObjects = pygame.sprite.Group()

    self.display_instructions1 = False
    self.display_instructions2 = False
    self.display_settings = False
    self.display_login_popup = False
    self.display_register_popup = False

    self.game = game_initialiser


  #  handles changes in the mode
  def switch_mode(self, newMode):
    for object in self.currentObjects: #  clear objects group
      self.currentObjects.remove(object)
      object.kill()
    self.currentMode = newMode

    if self.currentMode == self.gameMode_level1:
      self.game.level1_init()
    if self.currentMode == self.gameMode_level2:
      self.game.level2_init()
    if self.currentMode == self.gameMode_level3:
      self.game.level3_init()
    if self.currentMode == self.gameMode_mainMenu:
      self.game.mainMenu_init()
    if self.currentMode == self.gameMode_levelComplete:
      self.game.levelComplete_init()
    if self.currentMode == self.gameMode_gameOver:
      self.game.gameOver_init()
    if self.currentMode == self.gameMode_levelSelection:
      self.game.levelSelect_init()
    if self.currentMode == self.gameMode_login:
      self.game.login_init()
    if self.currentMode == self.gameMode_leaderboards:
      self.game.leaderboards_init()

  def login(self):
    # drawing
    self.game.screen.blit(self.game.loginImg, (350, 50))

    for button in self.game.buttons:
      self.game.screen.blit(button.image, button.rect)
      button.update()

    self.game.screen.blit(self.game.username_input_box.text_surface, (415, 250))
    self.game.screen.blit(self.game.password_input_box.text_surface, (415, 372))

    # login button
    if self.game.login_button.check_pressed():
      if self.game.user.check_login(self.game.username_input_box.text, self.game.password_input_box.text):
        self.switch_mode("mainMenu")
      else: # login does not work
        self.display_login_popup = True
      self.game.login_button.pressed = False

    # register button
    if self.game.register_button.check_pressed():
      if self.game.user.register(self.game.username_input_box.text, self.game.password_input_box.text):
        self.switch_mode("mainMenu")
      else: # username is taken
        self.display_register_popup = True
      self.game.register_button.pressed = False

    # draw and update the login incorrect popup
    if self.display_login_popup:
      self.game.screen.blit(self.game.loginIncorrectImg, (500, 300))

    if self.display_register_popup:
      self.game.screen.blit(self.game.registerIncorrectImg, (500, 300))

    if self.display_login_popup or self.display_register_popup:
      self.game.screen.blit(self.game.exit_popup_button.image, self.game.exit_popup_button.rect)
      self.game.exit_popup_button.update()
      if self.game.exit_popup_button.check_pressed(): # close popup if cross clicked
        self.game.exit_popup_button.pressed = False
        self.display_login_popup = False
        self.display_register_popup = False



  #  main menu
  def main_menu(self):
    for button in self.game.buttons: #  draw and update each button
      self.game.screen.blit(button.image, button.rect)
      button.update()

    self.game.screen.blit(self.game.titleImg, (300, 75))

    #  check button presses
    #  if pressed, switch to level selection mode
    if self.game.play_button.check_pressed() and (not (self.display_instructions1 or self.display_instructions2)) and (not self.display_settings):
      self.switch_mode("levelSelection")
      self.game.play_button.pressed = False
    #  if pressed, switch to leaderboard mode
    if self.game.leaderboards_button.check_pressed() and (not (self.display_instructions1 or self.display_instructions2)) and (not self.display_settings):
      self.switch_mode("leaderboards")
      self.game.leaderboards_button.pressed = False
    #  if pressed, display instructions and reset display instructions and pressed
    if self.game.instructions_button.check_pressed() and not self.display_settings:
      self.display_instructions1 = True
      self.game.instructions_button.pressed = False
    #  if pressed, display settings and reset display instructions and pressed
    if self.game.settings_button.check_pressed() and not (self.display_instructions1 or self.display_instructions2):
      self.display_settings = True
      self.game.settings_button.pressed = False

    #  display instructions
    if self.display_instructions1 or self.display_instructions2:
      if self.display_instructions1: #  display page 1
        self.game.screen.blit(self.game.instructions1Img, (300, 50))
      elif self.display_instructions2: #  display page 2
        self.game.screen.blit(self.game.instructions2Img, (300, 50))

      # draw characters
      wall_breaker = pygame.image.load("images/man/idleMan_wall.png")
      wall_breaker = pygame.transform.scale(wall_breaker, (50, 100))
      attacker = pygame.image.load("images/man/idleMan_attack.png")
      attacker = pygame.transform.scale(attacker, (50, 100))
      healer = pygame.image.load("images/man/idleMan_heal.png")
      healer = pygame.transform.scale(healer, (50, 100))

      self.game.screen.blit(wall_breaker, (450, 165))
      self.game.screen.blit(attacker, (675, 165))
      self.game.screen.blit(healer, (900, 165))

      # update and draw new buttons
      self.game.screen.blit(self.game.exit_instructions_button.image, (1000, 100))
      self.game.screen.blit(self.game.right_arrow_button.image, self.game.right_arrow_button.rect)
      self.game.screen.blit(self.game.left_arrow_button.image, self.game.left_arrow_button.rect)
      self.game.exit_instructions_button.update()
      self.game.right_arrow_button.update()
      self.game.left_arrow_button.update()


      #  if closed, set display instructions to false and reset pressed
      if self.game.exit_instructions_button.check_pressed():
        self.game.exit_instructions_button.pressed = False
        self.display_instructions1 = False
        self.display_instructions2 = False

    #  flip instructions page
    if self.game.left_arrow_button.check_pressed():
      self.display_instructions1 = True
      self.display_instructions2 = False
      self.game.left_arrow_button.pressed = False
    elif self.game.right_arrow_button.check_pressed():
      self.display_instructions1 = False
      self.display_instructions2 = True
      self.game.right_arrow_button.pressed = False

    #  display settings
    if self.display_settings:
      self.game.screen.blit(self.game.settingsImg, (450, 50))
      self.game.screen.blit(self.game.exit_settings_button.image, self.game.exit_settings_button.rect)
      self.game.exit_settings_button.update() 

      for button in self.game.controlButtons:
        button.update()
        if button.pressed:
          for character in self.game.characters:
            character.switch_control(button.currentKey)
          button.pressed = False
        self.game.screen.blit(button.image, button.rect)
      
      #  if closed
      if self.game.exit_settings_button.check_pressed():
        self.display_settings = False
        self.game.exit_settings_button.pressed = False

      #  control music
      if self.game.music_off_button.currentKey == "on":
        pygame.mixer.Sound.set_volume(self.game.game_music, 0.5)
      else:
        pygame.mixer.Sound.set_volume(self.game.game_music, 0)
      if self.game.sfx_off_button.currentKey == "on":
        pygame.mixer.Channel(0).set_volume(1)
      else:
        pygame.mixer.Channel(0).set_volume(0)
        
  def leaderboards(self):
    # update menu button
    self.game.screen.blit(self.game.menu_leaderboard_button.image, (1250, 25))
    self.game.menu_leaderboard_button.update()

    if self.game.menu_leaderboard_button.check_pressed(): # switch mode
      self.switch_mode("mainMenu")
      self.game.menu_leaderboard_button.pressed = False

    # drawing images
    self.game.screen.blit(self.game.leaderboardTitleImg, (450, 25))
    self.game.screen.blit(self.game.level1banner, (50, 100))
    self.game.screen.blit(self.game.level2banner, (500, 100))
    self.game.screen.blit(self.game.level3banner, (950, 100))

    # drawing scores
    key_iterator = iter(self.game.leaderboards.leaderboards)
    for i in range(0,3): #  iterate through levels
      next_key = next(key_iterator)
      for j in range(0,10): # iterate through numbers
        number = self.game.numbers[j]
        number_text_surface = self.game.font.render(number, True, (0, 0, 0))
        self.game.screen.blit(number_text_surface, (50 + (i * 450), 190 + (j * 61)))

        score = self.game.leaderboards.leaderboards[next_key][j]
        score_text_surface = self.game.font.render((str(score[1]) + " - " + str(score[0])), True, (0, 0, 0))
        self.game.screen.blit(score_text_surface, (100 + (i * 450), 190 + (j * 61)))
  def level_selection(self):
    for button in self.game.buttons: #  draw and update each button
      self.game.screen.blit(button.image, button.rect)
      button.update()

    if self.game.level1_button.check_pressed():
      self.switch_mode("level1")
    if self.game.level2_button.check_pressed():
      self.switch_mode("level2")
    if self.game.level3_button.check_pressed():
      self.switch_mode("level3")


  #  in game mode
  def ingame(self):
    #####  DRAWING  #####
    for collisionRect in self.game.collisionRects:
      self.game.screen.blit(collisionRect.image, collisionRect.rect)

    for bullet in self.game.bullets:
      self.game.screen.blit(bullet.image, bullet.rect)

    self.game.screen.blit(self.game.door.image, self.game.door.rect)

    #  scoring
    self.game.screen.blit(self.game.timerImg, (1200, 5))
    self.game.screen.blit(self.game.timer.text, (1250, 5))
    self.game.screen.blit(self.game.score.text, (900, 5))

    #  draw correct character
    if self.game.attacker.cycler_index == 0:
      self.game.screen.blit(self.game.wall_breaker.image, self.game.wall_breaker.pos)
    elif self.game.attacker.cycler_index == 1:
      self.game.screen.blit(self.game.attacker.image, self.game.attacker.pos)
    else:
      self.game.screen.blit(self.game.healer.image, self.game.healer.pos)


    #  display hearts
    for character in self.game.characters:
      if character.health == 4:
        self.game.screen.blit(self.game.heartImg, (1100, 70))
      else:
        self.game.screen.blit(self.game.lostHeartImg, (1100, 70))
      if character.health >= 3:
        self.game.screen.blit(self.game.heartImg, (1160, 70))
      else:
        self.game.screen.blit(self.game.lostHeartImg, (1160, 70))
      if character.health >= 2:
        self.game.screen.blit(self.game.heartImg, (1220, 70))
      else:
        self.game.screen.blit(self.game.lostHeartImg, (1220, 70))
      if character.health >= 1:
        self.game.screen.blit(self.game.heartImg, (1280, 70))
      else:
        self.game.screen.blit(self.game.lostHeartImg, (1280, 70))

    #####  FUNCTIONS  #####
    self.game.timer.tick()

    if self.game.timer.seconds % 6 == 0:
      pygame.mixer.Sound.play(self.game.game_music)

    # character functions
    for character in self.game.characters:
      character.image_update()
      character.collide(self.game.collisionRects)
      character.move_update(self.game.characters)
      if character.health_update(self.currentMode) == "gameOver": # switch to game over when player dies
        self.switch_mode("gameOver")
        pygame.mixer.Sound.stop(self.game.game_music)
        pygame.mixer.Channel(0).play(self.game.game_over_sound)

    # complete level
    if self.game.door.end_level(self.game.characters, self.gameMode_levelComplete) == "levelComplete":
      self.game.level = self.currentMode
      self.switch_mode("levelComplete")
      pygame.mixer.Sound.stop(self.game.game_music)
      pygame.mixer.Channel(0).play(self.game.level_complete_sound)

    # enemies
    for enemy in self.game.enemies:
      enemy.shoot_bullet(self.game.attacker)
    for bullet in self.game.bullets:
      bullet.update(bullet, self.game.bullets, self.game.characters, self.game.platforms)
      if bullet.check_hit(self.game.characters): # play hit sound
        pygame.mixer.Channel(0).play(self.game.hit_sound)

  
  #  level complete mode
  def level_complete(self):
    # drawing
    self.game.screen.blit(self.game.levelCompleteImg, (150, 100))

    score_text_rect = self.game.score.text.get_rect(center = (700, 420))
    self.game.screen.blit(self.game.score.text, score_text_rect)
    
    for button in self.game.buttons: #  draw and update each button
      self.game.screen.blit(button.image, button.rect)
      button.update()

    # check button presses
    if self.game.menu_button.check_pressed():
      self.switch_mode("mainMenu")
    if self.game.play_button.check_pressed():
      self.switch_mode("levelSelection")

  #  game over mode
  def game_over(self):
    self.game.screen.blit(self.game.gameOverImg, (150, 100))
    
    for button in self.game.buttons: #  draw and update each button
      self.game.screen.blit(button.image, button.rect)
      button.update()

    if self.game.menu_button.check_pressed():
      self.switch_mode("mainMenu")
    if self.game.play_button.check_pressed():
      self.switch_mode("levelSelection")