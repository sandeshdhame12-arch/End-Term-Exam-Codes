
import re

# Function to check password
def validate_password(password):

    pattern = r'^(?=.*[A-Z])(?=.*[a-z])(?=.*[0-9])(?=.*[@#$%&!]).{8,}$'

    if re.match(pattern, password):
        return True
    else:
        return False


# Open and read password file
with open("password.txt", "r") as file:

    for password in file:
        password = password.strip()

        if validate_password(password):
            print(password, "-> Valid Passsword")
        else:
            print(password, "-> Invalid Passsword")