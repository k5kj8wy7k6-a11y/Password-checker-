# Password Checker - by Leyla
import random
import string

def check_password(password):
    score = 0
    tips = []
    if len(password) >= 8:
        score += 2
    else:
        tips.append("Make it at least 8 characters")
    if any(c.islower() for c in password):
        score += 1
    else:
        tips.append("Add lowercase letters")
    if any(c.isupper() for c in password):
        score += 1
    else:
        tips.append("Add UPPERCASE letters")
    if any(c.isdigit() for c in password):
        score += 1
    else:
        tips.append("Add numbers")
    if any(c in "!@#$%^&*()_+-=" for c in password):
        score += 2
    else:
        tips.append("Add symbols like ! @ #")
    print(f"\nStrength score: {score}/7")
    if score <= 2:
        print("Result: WEAK")
    elif score <= 4:
        print("Result: MEDIUM")
    else:
        print("Result: STRONG")
    if tips:
        print("\nHow to make it better:")
        for tip in tips:
            print(f"- {tip}")

def generate_password():
    letters = string.ascii_letters + string.digits + "!@#$%^&*"
    new_pass = ''.join(random.choice(letters) for _ in range(12))
    print(f"\nYour strong password: {new_pass}")

print("=== PASSWORD CHECKER ===")
print("1 - Check my password")
print("2 - Generate a strong password")
choice = input("Choose 1 or 2: ")
if choice == "1":
    my_pass = input("Write your password: ")
    check_password(my_pass)
elif choice == "2":
    generate_password()