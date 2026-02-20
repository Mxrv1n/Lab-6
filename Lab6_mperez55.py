''''Name: Lab6_mperez55
Author: Marvin Perez
Purpose: User login system.
Date: 02/20/2026'''
usernames =  {"Marvin P" : "ultraCoolPassword14", "Dylan Y" : "notsocoolpassword77", "Brianna T" : "Imnotverycreativewithpasswords51", "Guest" :"Guest"}
print(usernames)
attempts = 0

while attempts <3:
    user = input("Please provide your username:")
    if user in usernames.keys():
        password = input("Please provide your password:")
        if password == usernames[user]:
            if user == "Guest":
                print("Welcome!")
                securityLevel = "Security level: Guest"
            else:
                print (f"Welcome {user}!")
                securityLevel = "Security Level: 1"
            print(securityLevel)
            break
        else:
            attempts+= 1
            print(f"Wrong password, please try again. {3 - attempts} left.")
    else:
        print("Username not found, please try again.")
if attempts == 3:
    print("Access Denied, youre account is now locked")