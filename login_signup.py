# 1- Sign Up
users = {}

def sign_up():
    # Users 
    # Teke the UserName
    name = input("What is first name?\n")
    nick_name = input("What is nick name?\n")
    user_name ="@" + name + "_" + nick_name

    # User is here?
    if user_name in users:
        print("Username teken")
        return
    

    # Take a password
    while True:    
        user_password = input("Enter password is strong:\n")
        len_password = len(user_password)

        # Has digit and upper
        has_digit = False
        has_upper = False
        for passd in user_password:
                if passd.isdigit():
                    has_digit = True
                if passd.isupper():
                    has_upper = True

        # Check password (Strong | Medium | Weak)
        if len_password < 8:
            print("Password is Weak!")
        elif len_password >= 12 and has_digit and has_upper:
            print("Password is Strong ✔")
            users[user_name] = user_password
            break
        

# 2- Login
def login():
    # Loop 3 tries

    for i in range(3):
        username = input("Enter your username:\n")
        password = input("Enter password:\n")

        if username in users and users[username] == password:
            print("Access grented")
            break
        else:
            print("Wrong username or password")
    else:
        print("Account Locked")
        


while True:
    choice = input("1- Sign up 2-Login 3- Exit: ")
    if choice == "1":
        sign_up()
    elif choice == "2":
        login()
    elif choice == "3":
        break