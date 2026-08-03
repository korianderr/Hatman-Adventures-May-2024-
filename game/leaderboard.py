import json

import pygame


class LeaderBoard():
    def __init__(self):
        try:
            with open("leaderboards.json") as file:
                self.leaderboards = json.load(file)  # load leaderboards dictionary
        except json.JSONDecodeError:  # if file does not exist, create leaderboards
            self.leaderboards = {
                "level1": [["", 0], ["", 0], ["", 0], ["", 0], ["", 0], ["", 0], ["", 0], ["", 0], ["", 0], ["", 0]],
                "level2": [["", 0], ["", 0], ["", 0], ["", 0], ["", 0], ["", 0], ["", 0], ["", 0], ["", 0], ["", 0]],
                "level3": [["", 0], ["", 0], ["", 0], ["", 0], ["", 0], ["", 0], ["", 0], ["", 0], ["", 0], ["", 0]]
            }

    def update_leaderboard(self, item, difficulty, username):
        leaderboard = self.leaderboards[difficulty] # access users scores

        # perform insertion sort
        if item > leaderboard[9][1]: #  if it is the 10th item
            leaderboard[9][1] = item
            leaderboard[9][0] = username

        i = 8
        while item > leaderboard[i][1] and i > -1: # swap items until place is found
            temp_score = leaderboard[i][1]
            temp_username = leaderboard[i][0]
            leaderboard[i][1] = item
            leaderboard[i][0] = username
            leaderboard[i+1][1] = temp_score
            leaderboard[i+1][0] = temp_username
            i -= 1

        self.leaderboards[difficulty] = leaderboard # update users scores

        with open("leaderboards.json", "w") as file: # overwrite file with new scores
            json.dump(self.leaderboards, file)