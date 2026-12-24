password = input("Enter your password: ")
re_enter_password = input("Re-enter your password: ")

if password == re_enter_password:
    print("Password confirmed.")
else:
    if password.casefold() == re_enter_password.casefold():
        print("Please check for the cases and Try again.")
    else:
        print("Passwords do not match.")
