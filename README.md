# Password Strength Checker

This is the project that remarks from scratch week 1 project as my first python project. this will be checking the strengths of the password that is being entered.

## Features
- Asks for a username and password in the terminal
- Rejects passwords which are shorter than 8 characters
- Requires at least one uppercase letter, one lowercase letter and one special character (`!@#$%^&*`)
- Rejects passwords which matches the username or the system user's real name
- Gives a strength score out of 8
- Keeps asking until a valid password is entered

## How to run
Requires Python 3.

```bash
git clone https://github.com/siluni-deshapriya/password-checker.git
cd password-checker
python3 main.py
```

## Example

Welcome to the password strength checker
Username: siluni
Password: siluni
Password must be at least 8 characters long
Password: siluniVijanssa@des
Password strength score is 8
Your password has met all the requirements. Well done!!


## What I learned
- Python basics which includes  input, loops, `if`/`elif`/`else`, functions and classes
- Using `any()` with generator expressions to check characters
- Using Git and GitHub to version and publish code

## Future improvements
- Hash passwords with a salt instead of keeping them as plain text
- Hide the password while typing using `getpass`
- Save users to a file and add a login check
- Require at least one digit for the password