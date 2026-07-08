Project Title : Password Strength Analyzer
Developed By  : Kotagiri Siri
Internship    : Cyber Security Internship
Language      : Python
Date          : 08-07-2026

Description:
This project analyzes the strength of a user-entered
password based on its length, uppercase letters,
lowercase letters, numbers, and special characters.
It also suggests a stronger password and prevents
password reuse using a password history file.

Features:
✔ Password length validation
✔ Uppercase, lowercase, number and special character detection
✔ Password strength analysis (Weak, Medium, Strong)
✔ Password improvement suggestions
✔ Strong password generator
✔ Password reuse prevention
✔ Exception handling
---------------------------------------------------------
"""

# Import required libraries
import re
import random
import string
import os

# File used to store previously used passwords
HISTORY_FILE = "password_history.txt"

# -------------------------------------------------------
# Function to load previously used passwords
# -------------------------------------------------------
def load_password_history():
    if os.path.exists(HISTORY_FILE):
        with open(HISTORY_FILE, "r") as file:
            return [line.strip() for line in file]
    return []

# -------------------------------------------------------
# Function to save password into history file
# -------------------------------------------------------
def save_password(password):
    with open(HISTORY_FILE, "a") as file:
        file.write(password + "\n")

# -------------------------------------------------------
# Function to check password strength
# -------------------------------------------------------
def check_password(password):

    score = 0
    feedback = []

    # Check password length
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters long.")

    # Extra point for passwords with 12 or more characters
    if len(password) >= 12:
        score += 1

    # Check uppercase letter
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter.")

    # Check lowercase letter
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter.")

    # Check number
    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Add at least one number.")

    # Check special character
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Add at least one special character.")

    # Decide password strength
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, feedback

# -------------------------------------------------------
# Function to generate a strong password
# -------------------------------------------------------
def generate_password(length=12):

    characters = string.ascii_letters + string.digits + "!@#$%^&*"

    while True:

        password = ''.join(random.choice(characters) for i in range(length))

        if (re.search(r"[A-Z]", password) and
            re.search(r"[a-z]", password) and
            re.search(r"\d", password) and
            re.search(r"[!@#$%^&*]", password)):
            return password

# =======================================================
#                 MAIN PROGRAM STARTS HERE
# =======================================================

print("========================================")
print("      PASSWORD STRENGTH ANALYZER")
print("========================================")

# Load old passwords
history = load_password_history()

# Exception handling for empty password
try:

    password = input("\nEnter your password: ").strip()

    if password == "":
        raise ValueError("Password cannot be empty.")

except ValueError as error:
    print("\nError :", error)
    exit()

print("\nChecking password security...")

# Check whether password was already used
if password in history:

    print("\nThis password has already been used.")
    print("Please choose a different password.")

else:

    strength, feedback = check_password(password)

    print("\n========== RESULT ==========")
    print("Password Strength :", strength)

    # Display suggestions
    if feedback:

        print("\nSecurity Suggestions:")

        for item in feedback:
            print("•", item)

    # Suggest a stronger password
    if strength != "Strong":

        print("\nSuggested Strong Password :")
        print(generate_password())

    else:

        print("\nExcellent!")
        print("Your password meets all security requirements.")

    # Save password into history
    save_password(password)

print("\n========================================")
print("Thank you for using Password Strength Analyzer.")
print("Stay Safe! Use Strong Passwords.")
print("========================================")