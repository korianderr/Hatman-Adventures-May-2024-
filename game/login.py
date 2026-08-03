import hashlib
import json


class LoginSystem:
    def __init__(self):
        try:
            with open("user_data.json", "r") as file:
                self.users = json.load(file) # create users dictionary using contents of file
        except json.JSONDecodeError:  # if file is empty
            self.users = {}

        #  indicates which user is playing
        self.current_user = "username"

    def check_login(self, username, password):
        #  take user input
        passwordInputHash = hashlib.md5(str.encode(password)).hexdigest()  # hash password

        if username in self.users:  # if username exists
            current_dict = self.users[username]  # set current user
            if current_dict["passwordHash"] == str(passwordInputHash):  # check password
                self.current_user = username
                return True
            else:
                return False

    def register(self, username, password):
        #  take user inputs
        passwordInputHash = hashlib.md5(str.encode(password)).hexdigest()

        if username in self.users:
            return False
        else:  # if user does not exist, create the user
            newUser = {
                "username": str(username),
                "passwordHash": str(passwordInputHash),
            }

            self.users[username] = newUser  # add user to users dictionary
            self.current_user = username # set the current username

            with open("user_data.json", "w") as file:
                json.dump(self.users, file)  # overwrite file with new users

            return True