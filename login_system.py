# PROBLEM STATEMENT
# Write a python program that simulates a basic login system
# the program should allow users to login using correct credentials from stored credentials in a dictionary.

# Stored user data
user={
    'raju':1817 ,
    'gangster':2026 ,
    'kohli':2016 ,
}

# USERNAME validation
def validate_username(username):
    if username in user :
        return True
    else :
        return False

# PIN VERIFICATION

def validate_pin(username,pin):
    if user[username]==pin:
        return True
    else:
        return False

# MAIN LOGIN FUNCTION
def login():
    attempts = 3
    while attempts > 0:

        username = input("Enter the username : ")
        if not validate_username(username):
            print("user not found !")
            continue

        try:
            pin = int(input("Enter 4 digit pin : "))
            if validate_pin(username = username, pin=pin):
                print("LOGIN SUCCESFULL !!!!")
                break
            else:
                attempts -=1
                print("WRONG PIN !!!")
                print("ATTEMPTS LEFT: ", attempts)
        except ValueError:
            print("Pin must be numbbers only !!! ")
    else:
        print("Account locked")

login()




