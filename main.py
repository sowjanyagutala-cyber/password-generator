import random
import string

def generate_password():
    length = int(input("Enter password length: "))
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))

    print("\nGenerated Password:", password)

    with open("passwords.txt", "a") as file:
        file.write(password + "\n")

    print("Password saved successfully!")

def check_strength():
    password = input("Enter password to check strength: ")

    strength = 0

    if len(password) >= 8:
        strength += 1
    if any(c.islower() for c in password):
        strength += 1
    if any(c.isupper() for c in password):
        strength += 1
    if any(c.isdigit() for c in password):
        strength += 1
    if any(c in string.punctuation for c in password):
        strength += 1

    print("\nPassword Strength:")

    if strength <= 2:
        print("Weak")
    elif strength <= 4:
        print("Medium")
    else:
        print("Strong")

while True:
    print("\n==============================")
    print(" PASSWORD GENERATOR ")
    print("==============================")
    print("1. Generate Password")
    print("2. Check Password Strength")
    print("3. Exit")

    choice = input("Enter your choice (1-3): ")

    if choice == "1":
        generate_password()

    elif choice == "2":
        check_strength()

    elif choice == "3":
        print("\nThank You! Exiting Program.")
        break

    else:
        print("Invalid Choice! Please Enter 1 to 3.")