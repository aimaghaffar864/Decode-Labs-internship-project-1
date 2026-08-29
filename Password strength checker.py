# Password Strength Checker
# DecodeLabs Project 1
# Pythonic Approach

import string


COMMON_PASSWORDS = {
    "password",
    "123456",
    "123456789",
    "qwerty",
    "admin",
    "welcome",
    "abc123",
    "password123"
}


def check_password_strength(password):
    score = 0
    feedback = []

    # Length Check
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters long.")

    # Uppercase Check
    if any(char.isupper() for char in password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter.")

    # Lowercase Check
    if any(char.islower() for char in password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter.")

    # Number Check
    if any(char.isdigit() for char in password):
        score += 1
    else:
        feedback.append("Add at least one number.")

    # Symbol Check
    if any(char in string.punctuation for char in password):
        score += 1
    else:
        feedback.append("Add at least one special character.")

    # Common Password Check
    if password.lower() in COMMON_PASSWORDS:
        return "WEAK", [
            "This password is commonly used and easily guessed."
        ]

    # Strength Rating
    if score <= 2:
        strength = "WEAK"
    elif score <= 4:
        strength = "MEDIUM"
    else:
        strength = "STRONG"

    return strength, feedback


def main():
    print("=" * 50)
    print("      PASSWORD STRENGTH CHECKER")
    print("=" * 50)

    password = input("\nEnter a password: ")

    strength, feedback = check_password_strength(password)

    print("\nPassword Strength:", strength)

    if feedback:
        print("\nSuggestions:")
        for item in feedback:
            print(f"- {item}")
    else:
        print("\nExcellent! Your password follows all security checks.")

    print("\nSecurity Analysis Complete.")


if __name__ == "__main__":
    main()