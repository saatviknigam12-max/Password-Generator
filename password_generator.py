# ==========================================
# WEEK 3 - SUNDAY
# PASSWORD GENERATOR PROJECT
# ==========================================

import random
import string


def generate_password(length):
    """
    Generate a random password of the given length.
    """

    characters = string.ascii_letters + string.digits + string.punctuation

    password = ""

    for i in range(length):
        password += random.choice(characters)

    return password


print("====================================")
print("       PASSWORD GENERATOR")
print("====================================")

while True:

    print("\n---------- MENU ----------")
    print("1. Generate Password")
    print("2. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        try:
            length = int(input("Enter password length: "))

            if length < 4:
                print("Password length should be at least 4.")
            else:
                password = generate_password(length)

                print("\nGenerated Password:")
                print(password)

        except ValueError:
            print("Please enter a valid number.")

    elif choice == "2":

        print("Thank you for using Password Generator!")
        break

    else:

        print("Invalid choice. Please try again.")