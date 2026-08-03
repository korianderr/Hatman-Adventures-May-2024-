import pygame, sys, os
from pygame.locals import QUIT

from characters import Attacker, WallBreaker, Healer
from door import Door
from enemy import Enemy
from platforms import Platform, Wall, Floor
from buttons import Button, ControlsButton, InputBox
from scoring import Timer, Score
from login import LoginSystem
from leaderboard import LeaderBoard

#  colours
white = 255, 255, 255
black = 0, 0, 0
red = 255, 0, 0
blue = 0, 0, 255

#  platform y placements
l1 = 610
l2 = 520
l3 = 430
l4 = 340
l5 = 260
l6 = 160

class GameInitialiser():
  def __init__(self):
    #  initialising the clock
    self.clock = pygame.time.Clock()
    self.fps = 60
    
    #  creating the window
    self.screen = pygame.display.set_mode((1400, 800))
    pygame.display.set_caption('Hatman Adventure')
    os.environ["SDL_VIDEO_CENTERED"] = "1"

    # user
    self.user = LoginSystem()

    # level indicator
    self.level = ""

    # leaderboards
    self.leaderboards = LeaderBoard()

    #  groups
    self.currentObjects = pygame.sprite.Group()
    self.bullets = pygame.sprite.Group()
    self.platforms = pygame.sprite.Group()
    self.collisionRects = pygame.sprite.Group()
    self.enemies = pygame.sprite.Group()
    self.characters = pygame.sprite.Group()
    self.attackRects = pygame.sprite.Group()
    self.walls = pygame.sprite.Group()
    
    #  creating characters
    self.wall_breaker = WallBreaker(33, 45, 150, l1 + 25, black, self.attackRects, self.walls, "up_button", "right_button", "left_button", "z_button", "x_button")
    self.attacker = Attacker(33, 45, 150, l1 + 25, red, self.attackRects, self.enemies, "up_button", "right_button", "left_button", "z_button", "x_button")
    self.healer = Healer(33, 45, 150, l1 + 25, blue, self.characters, "up_button", "right_button", "left_button", "z_button", "x_button")

    self.characters.add(self.wall_breaker, self.attacker, self.healer)
    self.currentObjects.add(self.characters)

    #####  sounds
    self.game_music = pygame.mixer.Sound("sounds/game_music.mp3")
    self.game_over_sound = pygame.mixer.Sound("sounds/game_over_sound.wav")
    self.level_complete_sound = pygame.mixer.Sound("sounds/level_complete_sound.wav")
    self.hit_sound = pygame.mixer.Sound("sounds/hit_sound.wav")

    #####  images
    #  main menu
    self.titleImg = pygame.image.load("images/game states/title.png")
    self.titleImg = pygame.transform.scale(self.titleImg, (800, 300))

    #  login images
    self.loginImg = pygame.image.load("images/login/login.png")
    self.loginImg = pygame.transform.scale(self.loginImg, (700, 700))

    self.loginIncorrectImg = pygame.image.load("images/login/login_incorrect_img.png")
    self.loginIncorrectImg = pygame.transform.scale(self.loginIncorrectImg, (400, 200))

    self.registerIncorrectImg = pygame.image.load("images/login/register_incorrect_img.png")
    self.registerIncorrectImg = pygame.transform.scale(self.registerIncorrectImg, (400, 200))

    self.loginButtonImg = pygame.image.load("images/buttons/login_button.png")
    self.loginButtonImg = pygame.transform.scale(self.loginButtonImg, (500, 75))
    self.loginButtonHoverImg = pygame.image.load("images/buttons/loginhover_button.png")
    self.loginButtonHoverImg = pygame.transform.scale(self.loginButtonHoverImg, (500, 75))

    self.registerButtonImg = pygame.image.load("images/buttons/register_button.png")
    self.registerButtonImg = pygame.transform.scale(self.registerButtonImg, (500, 75))
    self.registerButtonHoverImg = pygame.image.load("images/buttons/registerhover_button.png")
    self.registerButtonHoverImg = pygame.transform.scale(self.registerButtonHoverImg, (500, 75))

    #  leaderboard images
    self.leaderboardTitleImg = pygame.image.load("images/leaderboard/leaderboard_title_img.png")
    self.leaderboardTitleImg = pygame.transform.scale(self.leaderboardTitleImg, (500, 50))

    self.level1banner = pygame.image.load("images/leaderboard/level1banner.png")
    self.level1banner = pygame.transform.scale(self.level1banner, (400, 65))
    self.level2banner = pygame.image.load("images/leaderboard/level2banner.png")
    self.level2banner = pygame.transform.scale(self.level2banner, (400, 65))
    self.level3banner = pygame.image.load("images/leaderboard/level3banner.png")
    self.level3banner = pygame.transform.scale(self.level3banner, (400, 65))

    #  in game images
    self.heartImg = pygame.image.load("images/in game/heart.png")
    self.heartImg = pygame.transform.scale(self.heartImg, (50, 50))

    self.lostHeartImg = pygame.image.load("images/in game/heartblack.png")
    self.lostHeartImg = pygame.transform.scale(self.lostHeartImg, (50, 50))

    self.timerImg = pygame.image.load("images/in game/timer.png")
    self.timerImg = pygame.transform.scale(self.timerImg, (40, 40))

    self.enemyImg = pygame.image.load("images/in game/enemy.png")
    self.enemyImg = pygame.transform.scale(self.enemyImg, (20, 30))
    
    #  game state images
    self.levelCompleteImg = pygame.image.load("images/game states/LEVELCOMPLETE.png")
    self.levelCompleteImg = pygame.transform.scale(self.levelCompleteImg, (1100, 300))

    self.gameOverImg = pygame.image.load("images/game states/GAMEOVER.png")
    self.gameOverImg = pygame.transform.scale(self.gameOverImg, (1100, 300))

    self.instructions1Img = pygame.image.load("images/game states/instructions1.png")
    self.instructions1Img = pygame.transform.scale(self.instructions1Img, (800, 700))
    self.instructions2Img = pygame.image.load("images/game states/instructions2.png")
    self.instructions2Img = pygame.transform.scale(self.instructions2Img, (800, 700))

    self.settingsImg = pygame.image.load("images/game states/settings.png")
    self.settingsImg = pygame.transform.scale(self.settingsImg, (500, 700))

    #####  button images
    #  leaderboard
    self.menuLeaderboardButtonImg = pygame.image.load("images/buttons/menuLeaderboard_button.png")
    self.menuLeaderboardButtonImg = pygame.transform.scale(self.menuLeaderboardButtonImg, (100, 50))
    self.menuLeaderboardButtonHoverImg = pygame.image.load("images/buttons/menuLeaderboardHover_button.png")
    self.menuLeaderboardButtonHoverImg = pygame.transform.scale(self.menuLeaderboardButtonHoverImg, (100, 50))

    #  main menu
    self.playButtonImg = pygame.image.load("images/buttons/play.png")
    self.playButtonImg_menu = pygame.transform.scale(self.playButtonImg, (400, 160))
    self.playButtonHoverImg = pygame.image.load("images/buttons/playhover.png")
    self.playButtonHoverImg_menu = pygame.transform.scale(self.playButtonHoverImg, (400, 160))

    self.leaderboardButtonImg = pygame.image.load("images/buttons/leaderboard_button.png")
    self.leaderboardButtonImg = pygame.transform.scale(self.leaderboardButtonImg, (400, 80))
    self.leaderboardButtonHoverImg = pygame.image.load("images/buttons/leaderboardHover_button.png")
    self.leaderboardButtonHoverImg = pygame.transform.scale(self.leaderboardButtonHoverImg, (400, 80))

    self.instructionsButtonImg = pygame.image.load("images/buttons/instructions_button.png")
    self.instructionsButtonImg = pygame.transform.scale(self.instructionsButtonImg, (190, 80))
    self.instructionsButtonHoverImg = pygame.image.load("images/buttons/instructionshover_button.png")
    self.instructionsButtonHoverImg = pygame.transform.scale(self.instructionsButtonHoverImg, (190, 80))

    self.exitButtonImg = pygame.image.load("images/buttons/cross.png")
    self.exitButtonImg = pygame.transform.scale(self.exitButtonImg, (50, 50))

    self.leftArrowButtonImg = pygame.image.load("images/buttons/left_arrow.png")
    self.leftArrowButtonImg = pygame.transform.scale(self.leftArrowButtonImg, (30, 50))
    self.rightArrowButtonImg = pygame.image.load("images/buttons/right_arrow.png")
    self.rightArrowButtonImg = pygame.transform.scale(self.rightArrowButtonImg, (30, 50))

    self.settingsButtonImg = pygame.image.load("images/buttons/settings_button.png")
    self.settingsButtonImg = pygame.transform.scale(self.settingsButtonImg, (190, 80))
    self.settingsButtonHoverImg = pygame.image.load("images/buttons/settingshover_button.png")
    self.settingsButtonHoverImg = pygame.transform.scale(self.settingsButtonHoverImg, (190, 80))

    #  movement keys
    self.upButtonImg = pygame.image.load("images/controlKeys/up_button.png")
    self.upButtonImg = pygame.transform.scale(self.upButtonImg, (50, 50))
    self.leftButtonImg = pygame.image.load("images/controlKeys/left_button.png")
    self.leftButtonImg = pygame.transform.scale(self.leftButtonImg, (50, 50))
    self.rightButtonImg = pygame.image.load("images/controlKeys/right_button.png")
    self.rightButtonImg = pygame.transform.scale(self.rightButtonImg, (50, 50))
    
    self.wButtonImg = pygame.image.load("images/controlKeys/w_button.png")
    self.wButtonImg = pygame.transform.scale(self.wButtonImg, (50, 50))
    self.aButtonImg = pygame.image.load("images/controlKeys/a_button.png")
    self.aButtonImg = pygame.transform.scale(self.aButtonImg, (50, 50))
    self.dButtonImg = pygame.image.load("images/controlKeys/d_button.png")
    self.dButtonImg = pygame.transform.scale(self.dButtonImg, (50, 50))

    #  character keys
    self.xButtonImg = pygame.image.load("images/controlKeys/x_button.png")
    self.xButtonImg = pygame.transform.scale(self.xButtonImg, (50, 50))
    self.zButtonImg = pygame.image.load("images/controlKeys/z_button.png")
    self.zButtonImg = pygame.transform.scale(self.zButtonImg, (50, 50))
    
    self.qButtonImg = pygame.image.load("images/controlKeys/q_button.png")
    self.qButtonImg = pygame.transform.scale(self.qButtonImg, (50, 50))
    self.eButtonImg = pygame.image.load("images/controlKeys/e_button.png")
    self.eButtonImg = pygame.transform.scale(self.eButtonImg, (50, 50))

    #  sound
    self.speakerImg = pygame.image.load("images/controlKeys/speaker_img.png")
    self.speakerImg = pygame.transform.scale(self.speakerImg, (65, 65))
    self.speakerOffImg = pygame.image.load("images/controlKeys/speaker_off_img.png")
    self.speakerOffImg = pygame.transform.scale(self.speakerOffImg, (65, 65))

    #  level selection
    self.level1ButtonImg = pygame.image.load("images/buttons/level1.png")
    self.level1ButtonImg = pygame.transform.scale(self.level1ButtonImg, (400, 160))
    self.level1ButtonHoverImg = pygame.image.load("images/buttons/level1hover.png")
    self.level1ButtonHoverImg = pygame.transform.scale(self.level1ButtonHoverImg, (400, 160))

    self.level2ButtonImg = pygame.image.load("images/buttons/level2.png")
    self.level2ButtonImg = pygame.transform.scale(self.level2ButtonImg, (400, 160))
    self.level2ButtonHoverImg = pygame.image.load("images/buttons/level2hover.png")
    self.level2ButtonHoverImg = pygame.transform.scale(self.level2ButtonHoverImg, (400, 160))

    self.level3ButtonImg = pygame.image.load("images/buttons/level3.png")
    self.level3ButtonImg = pygame.transform.scale(self.level3ButtonImg, (400, 160))
    self.level3ButtonHoverImg = pygame.image.load("images/buttons/level3hover.png")
    self.level3ButtonHoverImg = pygame.transform.scale(self.level3ButtonHoverImg, (400, 160))

    #  game over / win screen
    self.playButtonImg_endlevel = pygame.transform.scale(self.playButtonImg, (200, 100))
    self.playButtonHoverImg_endlevel = pygame.transform.scale(self.playButtonHoverImg, (200, 100))

    self.menuButtonImg = pygame.image.load("images/buttons/menu.png")
    self.menuButtonImg = pygame.transform.scale(self.menuButtonImg, (200, 100))
    self.menuButtonHoverImg = pygame.image.load("images/buttons/menuhover.png")
    self.menuButtonHoverImg = pygame.transform.scale(self.menuButtonHoverImg, (200, 100))
    
  def login_init(self):
    self.login_button = Button(450, 450, 300, 80, self.loginButtonImg, self.loginButtonHoverImg)
    self.register_button = Button(450, 575, 300, 80, self.registerButtonImg, self.registerButtonHoverImg)
    self.exit_popup_button = Button(820, 340, 50, 50, self.exitButtonImg, self.exitButtonImg)

    self.username_input_box = InputBox(410, 245, 575, 40)
    self.password_input_box = InputBox(410, 367, 575, 42)

    self.buttons = pygame.sprite.Group()
    self.buttons.add(self.login_button, self.register_button, self.username_input_box, self.password_input_box)
    self.currentObjects.add(self.buttons, self.exit_popup_button, self.username_input_box, self.password_input_box)

  def mainMenu_init(self):
    self.play_button = Button(500, 420, 400, 160, self.playButtonImg_menu, self.playButtonHoverImg_menu)
    self.leaderboards_button = Button(500, 590, 400, 80, self.leaderboardButtonImg, self.leaderboardButtonHoverImg)
    
    self.instructions_button = Button(500, 680, 205, 80, self.instructionsButtonImg, self.instructionsButtonHoverImg)
    self.exit_instructions_button = Button(1000, 100, 50, 50, self.exitButtonImg, self.exitButtonImg)
    self.left_arrow_button = Button(650, 650, 45, 50, self.leftArrowButtonImg, self.leftArrowButtonImg)
    self.right_arrow_button = Button(720, 650, 45, 50, self.rightArrowButtonImg, self.rightArrowButtonImg)

    self.settings_button = Button(705, 680, 205, 80, self.settingsButtonImg, self.settingsButtonHoverImg)
    self.exit_settings_button = Button(880, 70, 50, 50, self.exitButtonImg, self.exitButtonImg)

    self.jump_button = ControlsButton(878, 330, 50, 50, self.upButtonImg, self.wButtonImg, "up", "w")
    self.left_button = ControlsButton(878, 464, 50, 50, self.leftButtonImg, self.aButtonImg, "left", "a")
    self.right_button = ControlsButton(878, 397, 50, 50, self.rightButtonImg, self.dButtonImg, "right", "d")
    self.switch_button = ControlsButton(878, 263, 50, 50, self.zButtonImg, self.qButtonImg, "z", "q")
    self.skill_button = ControlsButton(878, 196, 50, 50, self.xButtonImg, self.eButtonImg, "x", "e")

    self.music_off_button = ControlsButton(500, 665, 65, 65, self.speakerImg, self.speakerOffImg, "on", "off")
    self.sfx_off_button = ControlsButton(795, 665, 65, 65, self.speakerImg, self.speakerOffImg, "on", "off")
    
    self.controlButtons = pygame.sprite.Group()
    self.controlButtons.add(self.jump_button, self.left_button, self.right_button, self.switch_button, self.skill_button, self.music_off_button, self.sfx_off_button)
    
    self.buttons = pygame.sprite.Group()
    self.buttons.add(self.play_button, self.instructions_button, self.settings_button, self.leaderboards_button)
    self.currentObjects.add(self.buttons, self.exit_instructions_button, self.exit_settings_button, self.controlButtons)

  def leaderboards_init(self):
    self.font = pygame.font.Font("Minecraft.ttf", 25)
    self.numbers = ["1.", "2.", "3.", "4.", "5.", "6.", "7.", "8.", "9.", "10."]

    self.menu_leaderboard_button = Button(1250, 25, 100, 50, self.menuLeaderboardButtonImg, self.menuLeaderboardButtonHoverImg)

  def level_init(self):
    self.bullets = pygame.sprite.Group()
    self.platforms = pygame.sprite.Group()
    self.collisionRects = pygame.sprite.Group()
    self.enemies = pygame.sprite.Group()
    self.characters = pygame.sprite.Group()
    self.attackRects = pygame.sprite.Group()
    self.walls = pygame.sprite.Group()

    ###  scoring
    self.timer = Timer()
    self.score = Score()

    ###  characters
    self.characters.add(self.wall_breaker, self.attacker, self.healer)

    #  reset attributes
    for character in self.characters:
      character.cycler_index = 0
      character.pos.x = 150
      character.pos.y = l1 + 25
      character.rect.topleft = character.pos
      character.health = 4
      character.attackRects = self.attackRects

    self.healer.skillUsed = False

    ###  border and floor
    floor = Platform(1300, 10, 50, 700, black)
    borderLeft = Platform(10, 705, 50, 50, black)
    borderRight = Platform(10, 700, 1345, 50, black)
    borderTop = Platform(1300, 10, 50, 50, black)
    borderBottom = Platform(1305, 10, 50, 745, black)

    self.platforms.add(floor, borderLeft, borderRight, borderTop, borderBottom)

  def level1_init(self):
    self.level_init()

    #  door
    self.door = Door(50, 70, 250, l6)

    ###  enemies
    enemy1 = Enemy(50, 50, 600, 650, red, self.bullets, self.score)
    enemy2 = Enemy(50, 50, 1100, l3 - 50, red, self.bullets, self.score)
    enemy3 = Enemy(50, 50, 100, l5 - 50, red, self.bullets, self.score)
    enemy4 = Enemy(50, 50, 1200, l5 - 50, red, self.bullets, self.score)
    enemy5 = Enemy(50, 50, 1150, l1 - 50, red, self.bullets, self.score)
    
    #  level platforms
    platform1 = Floor(360, 20, 300, l1, black)
    platform2 = Floor(200, 20, 1080, l1, black)
    platform3 = Floor(400, 20, 700, l2, black)
    platform4 = Floor(160, 20, 1000, l3, black)
    platform5 = Floor(240, 20, 500, (l4 + l5) / 2, black)
    platform6 = Floor(240, 20, 1100, l5, black)
    platform7 = Floor(200, 20, 240, l4, black)
    platform8 = Floor(220, 20, 60, l5, black)
    platform9 = Floor(200, 20, 150, l6, black)
    platform10 = Floor(130, 20, 800, (l3 + l4) / 2, black)
    platform11 = Floor(100, 20, 960, (l4 + l5) / 2, black)
    platform12 = Floor(100, 20, 1245, l2, black)

    #  walls
    wall1 = Wall(40, 70, 500, 630, black, self.score)
    wall2 = Wall(40, 70, 1080, l1 - 70, black, self.score)
    wall3 = Wall(40, 70, 1040, l2 - 70, black, self.score)
    wall4 = Wall(40, 80, 160, l5 - 80, black, self.score)
    
    #  add to group
    
    self.walls.add(wall1, wall2, wall3, wall4)
    self.wall_breaker.walls = self.walls #  update walls for wall breaker
    
    self.platforms.add(platform1, platform2, platform3, platform4, platform5, platform6, platform7, platform8, platform9, platform10, platform11, platform12, self.walls)

    self.enemies.add(enemy1, enemy2, enemy3, enemy4, enemy5)
    self.attacker.enemies = self.enemies #  update enemies for attacker
    
    self.collisionRects.add(self.platforms, self.bullets, self.enemies, self.walls)

    self.currentObjects.add(self.collisionRects, self.characters, self.door, self.attackRects, self.walls)

  def level2_init(self):
    self.level_init()

    #  door
    self.door = Door(50, 70, 250, l6)

    ###  enemies
    enemy1 = Enemy(50, 50, 375, 650, red, self.bullets, self.score)
    enemy2 = Enemy(50, 50, 1100, l2 - 50, red, self.bullets, self.score)
    enemy3 = Enemy(50, 50, 475, l2 - 50, red, self.bullets, self.score)
    enemy4 = Enemy(50, 50, 800, (l3 + l4) / 2 - 50, red, self.bullets, self.score)
    enemy5 = Enemy(50, 50, 950, l6 - 50, red, self.bullets, self.score)
    enemy6 = Enemy(50, 50, 1050, l6 - 50, red, self.bullets, self.score)
    enemy7 = Enemy(50, 50, 325, l6 - 50, red, self.bullets, self.score)

    #  level platforms
    platform1 = Floor(400, 20, 200, l1, black)
    platform2 = Floor(150, 20, 1195, l1, black)
    platform3 = Floor(150, 20, 700, (l1 + l2) / 2, black)
    platform4 = Floor(200, 20, 1025, l2, black)
    platform5 = Floor(240, 20, 100, (l2 + l3) / 2, black)
    platform6 = Floor(150, 20, 425, l2, black)
    platform7 = Floor(100, 20, 300, (l3 + l4) / 2, black)
    platform8 = Floor(450, 20, 550, (l3 + l4) / 2, black)
    platform9 = Floor(300, 20, 625, (l4 + l5) / 2, black)
    platform10 = Floor(245, 20, 1100, l3,  black)
    platform11 = Floor(300, 20, 1045, l5, black)
    platform12 = Floor(300, 20, 845, l6, black)
    platform13 = Floor(100, 20, 450, l5, black)
    platform14 = Floor(100, 20, 60, l5, black)
    platform15 = Floor(300, 20, 150, l6, black)
    platform16 = Floor(75, 20, 175, l4, black)

    #  walls
    wall1 = Wall(40, 70, 300, l1 + 20, black, self.score)
    wall2 = Wall(40, 70, 880, (l3 + l4) / 2 - 70, black, self.score)
    wall3 = Wall(40, 70, 1175, l2 - 70, black, self.score)
    wall4 = Wall(40, 100, 1000, l6 - 100, black, self.score)

    self.walls.add(wall1, wall2, wall3, wall4)
    self.wall_breaker.walls = self.walls #  update walls for wall breaker

    self.platforms.add(platform1, platform2, platform3, platform4, platform5, platform6, platform7, platform8, platform9, platform10, platform11, platform12, platform13, platform14, platform15, platform16, self.walls)

    self.enemies.add(enemy1, enemy2, enemy3, enemy4, enemy5, enemy6, enemy7)
    self.attacker.enemies = self.enemies #  update enemies for attacker

    self.collisionRects.add(self.platforms, self.bullets, self.enemies, self.walls)

    self.currentObjects.add(self.collisionRects, self.characters, self.door, self.attackRects, self.walls)

  def level3_init(self):
    self.level_init()

    #  door
    self.door = Door(50, 70, 250, l6)

    ###  enemies
    enemy1 = Enemy(50, 50, 50, 650, red, self.bullets, self.score)
    enemy2 = Enemy(50, 50, 550, l1 - 50, red, self.bullets, self.score)
    enemy3 = Enemy(50, 50, 1240, l2 - 50, red, self.bullets, self.score)
    enemy4 = Enemy(50, 50, 340, (l2 + l3) / 2 - 50, red, self.bullets, self.score)
    enemy5 = Enemy(50, 50, 750, l3 - 50, red, self.bullets, self.score)
    enemy6 = Enemy(50, 50, 850, l4 - 50, red, self.bullets, self.score)
    enemy7 = Enemy(50, 50, 80, l3 - 50, red, self.bullets, self.score)
    enemy8 = Enemy(50, 50, 1200, l5 - 50, red, self.bullets, self.score)
    enemy9 = Enemy(50, 50, 150, l6 - 50, red, self.bullets, self.score)

    #  level platforms
    platform1 = Floor(400, 20, 300, l1, black)
    platform2 = Floor(85, 20, 60, l1, black)
    platform3 = Floor(150, 20, 1000, l1, black)
    platform4 = Floor(100, 20, 1200, l2, black)
    platform5 = Floor(150, 20, 1050, l3, black)
    platform6 = Floor(75, 20, 1015, (l3 + l4) / 2, black)
    platform7 = Floor(225, 20, 450, l2, black)
    platform8 = Floor(100, 20, 300, (l2 + l3) / 2, black)
    platform9 = Floor(200, 20, 60, l3, black)
    platform10 = Floor(300, 20, 575, l3, black)
    platform11 = Floor(350, 20, 650, l4, black)
    platform12 = Floor(100, 20, 425, (l5 + l6) / 2, black)
    platform13 = Floor(325, 20, 525, l5, black)
    platform14 = Floor(300, 20, 100, l6, black)
    platform15 = Floor(240, 20, 1100, l5, black)
    platform16 = Floor(200, 20, 1140, l6, black)
    platform17 = Floor(150, 20, 60, l4, black)

    #  walls
    wall1 = Wall(40, 70, 100, 630, black, self.score)
    wall2 = Wall(40, 70, 500, l1 - 70, black, self.score)
    wall3 = Wall(40, 60, 750, l4 - 60, black, self.score)
    wall4 = Wall(40, 70, 700, l3 - 70, black, self.score)
    wall5 = Wall(40, 100, 320, l6 - 100, black, self.score)
    wall6 = Wall(40, 80, 1150, l5 - 80, black, self.score)
    wall7 = Wall(40, 70, 125, l3 - 70, black, self.score)


    #  add to group

    self.walls.add(wall1, wall2, wall3, wall4, wall5, wall6, wall7)
    self.wall_breaker.walls = self.walls #  update walls for wall breaker

    self.platforms.add(platform1, platform2, platform3, platform4, platform5, platform6, platform7, platform8, platform9, platform10, platform11, platform12, platform13, platform14, platform15, platform16, platform17, self.walls)

    self.enemies.add(enemy1, enemy2, enemy3, enemy4, enemy5, enemy6, enemy7, enemy8, enemy9)
    self.attacker.enemies = self.enemies  # update enemies for attacker

    self.collisionRects.add(self.platforms, self.bullets, self.enemies, self.walls)

    self.currentObjects.add(self.collisionRects, self.characters, self.door, self.attackRects, self.walls)
    
  def gameOver_init(self):
    #  buttons
    self.play_button = Button(490, 500, 200, 100, self.playButtonImg_endlevel, self.playButtonHoverImg_endlevel)
    self.menu_button = Button(710, 500, 200, 100, self.menuButtonImg, self.menuButtonHoverImg)
    self.buttons = pygame.sprite.Group()
    self.buttons.add(self.play_button, self.menu_button)
    self.currentObjects = self.buttons
  

  def levelComplete_init(self):
    #  buttons
    self.play_button = Button(490, 500, 200, 100, self.playButtonImg_endlevel, self.playButtonHoverImg_endlevel)
    self.menu_button = Button(710, 500, 200, 100, self.menuButtonImg, self.menuButtonHoverImg)
    self.buttons = pygame.sprite.Group()
    self.buttons.add(self.play_button, self.menu_button)
    self.currentObjects = self.buttons

    #  score
    self.score.calculate_score(self.timer)
    self.leaderboards.update_leaderboard(self.score.score, self.level, self.user.current_user)

  def levelSelect_init(self):
    self.level1_button = Button(50, 360, 400, 160, self.level1ButtonImg, self.level1ButtonHoverImg)
    self.level2_button = Button(500, 360, 400, 160, self.level2ButtonImg, self.level2ButtonHoverImg)
    self.level3_button = Button(950, 360, 400, 160, self.level3ButtonImg, self.level3ButtonHoverImg)
    self.buttons = pygame.sprite.Group()
    self.buttons.add(self.level1_button, self.level2_button, self.level3_button)
    self.currentObjects = self.buttons