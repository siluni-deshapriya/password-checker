import os

print("Welcome to the password strength checker")
class User:
    def __init__(self,username,password):
        self.username=username
        self.password=password

strength = 8
special =("!@#$%^&*")
name=os.environ.get("USER")
username = input("Username:")

while True:
    password = input("Password:")

    if len(password)<8:
        print ("Password strength score is ",strength-6)
        print("\n\tPassword must be at least 8 characters long")

    elif not(any (c.isupper() for c in password) and
            any (c.islower() for c in password) and
            any (c in special for c in password)):
        print("password strength score is ",strength-4)
        print("\n\tPassword must contain at least one Uppercase, Lowercase and a special character")

    elif(password==username or password==name):
        print("password strength score is ",strength-2)
        print("\n\tPassword cannot be the Username or the name of the user")

    else:
        user = User(username,password)
        print("Password strength score is ",strength,"\n\n\tYour Password has met all the requirements. Well done!!")
        break