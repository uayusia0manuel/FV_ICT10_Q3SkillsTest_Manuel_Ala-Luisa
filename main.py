from pyscript import display, document #importing from html

def create(e):
    document.getElementById("output").innerHTML = "" #clears the output div for new input

    username = document.getElementById("username").value # gets the username input
    password = document.getElementById("password").value # gets the password input
    username_length = len(username) # gets the length of the username
    password_length = len(password) # gets the length of the password

    # checks if username meets the required length
    if username_length < 7:
        display(f"Username too short. Add at least {7 - username_length} more characters to proceed.", target="output")

    # checks if password meets the required length
    elif password_length < 10:
        display(f"Password too short. Add at least {10 - password_length} more characters to proceed.", target="output")

    # checks if password contains at least 1 number
    elif password.isalpha():
        display(f"Password must contain at least 1 number. Add a number to proceed.", target="output")

    # checks if password contains at least 1 letter
    elif password.isdigit():
        display(f"Password must contain at least 1 letter. Add a letter to proceed.", target="output")

    # when all checks pass
    else:
        display(f"Account Created!", target="output")