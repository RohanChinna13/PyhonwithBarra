password = input("Enter your password: ")
password = password.strip()
if password == "":
    print("Password cannot be empty.")
if not (len(password) > 8):
    print("Password must contain more than 8 characters.")
if not (password.upper().count("A") != 1 and password.lower().count("a") != 1):
    print("Password must contain at least one uppercase and one lowercase letter.")
if not (password[0].isalnum() or password[-1].isalnum()):
    print("Password must contain at least one special character.")
else:
    print("Password accepted.")
