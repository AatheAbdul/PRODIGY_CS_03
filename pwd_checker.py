import re

def check_password_strength(password):
    score = 0
    feedback = []

    # Length check
    if len(password) >= 8:
        score += 1
    else:
        feedback.append("🔴 Make it at least 8 characters long.")

    # Lowercase check
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("🔴 Add lowercase letters.")

    # Uppercase check
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("🔴 Add uppercase letters.")

    # Digit check
    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("🔴 Add numbers.")

    # Special character check
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("🔴 Add special characters (e.g., !, @, #).")

    # Strength evaluation
    if score == 5:
        strength = "🟢 Strong Password!"
    elif score >= 3:
        strength = "🟡 Medium Strength. Improve it!"
    else:
        strength = "🔴 Weak Password!"

    return strength, feedback

def main():
    print("🔐 Password Strength Checker")
    password = input("Enter a password to test: ")
    strength, suggestions = check_password_strength(password)

    print("\nStrength:", strength)
    if suggestions:
        print("Suggestions to improve:")
        for s in suggestions:
            print(s)

if __name__ == "__main__":
    main()
