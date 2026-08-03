import pygame, sys, os
from pygame.locals import QUIT

pygame.init()

#  keeps track of time in game 
class Timer():
  def __init__(self):
    self.frames = 0
    self.seconds = 0
    self.minutes = 0
    self.pause = False

    self.font = pygame.font.SysFont('Courier', 35)
    self.text = self.font.render('00:00', True, (0,0,0), (255,255,255))

  #  increase the time by 1/60 each frame (1 second)
  def tick(self):
    if not self.pause: 
      self.frames += 1
      if self.frames == 60: #  update seconds
        self.frames = 0
        self.seconds += 1
        if self.seconds == 60: #  update minutes 
          self.seconds = 0
          self.minutes += 1 
        #  create double digits
        if self.seconds < 10:
          secondsString = "0" + str(self.seconds)
        else:
          secondsString = str(self.seconds)
        if self.minutes < 10:
          minutesString = "0" + str(self.minutes)
        else:
          minutesString = str(self.minutes)
        self.text = self.font.render(minutesString + ":" + secondsString, True, (0,0,0), (255,255,255)) #  update text

#  keep track of current score
class Score():
  def __init__(self):
    self.font = pygame.font.SysFont("Courier", 35)
    self.text = self.font.render("Score: 00000", True, (150,150,150), (255,255,255))
    self.score = 0

  #  increase score
  def add_score(self, increment):
    self.score += increment
    if self.score < 10:
      scoreString = "0000" + str(self.score)
    elif self.score < 100:
      scoreString = "000" + str(self.score)
    elif self.score < 1000:
      scoreString = "00" + str(self.score)
    elif self.score < 10000:
      scoreString = "0" + str(self.score)
    else:
      scoreString = str(self.score)
    self.text = self.font.render(("Score: " + scoreString), True, (150,150,150), (255,255,255)) #  update text

  #  calculate final score considering time
  def calculate_score(self, timer):
    time = timer.minutes * 60 + timer.seconds #  reduce time to seconds
  
    if self.score >= (time * 5): #  limit score
      self.score -= time * 5
    else:
      self.score = 0
    self.text = self.font.render(("You scored " + str(self.score)) + " points!", True, (150,150,150), (255,255,255)) #  update text