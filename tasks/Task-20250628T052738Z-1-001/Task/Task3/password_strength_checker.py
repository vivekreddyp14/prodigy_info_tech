import re
from collections import Counter

def evaluate_password_strength(password):
    
    score = 0
    feedback = []

    
    if len(password) < 8:
        feedback.append("Password should be at least 8 characters long.")
    else:
        score += 1

   
    if not re.search(r"\d", password):
        feedback.append("Password should include at least one digit.")
    else:
        score += 1

    
    if not re.search(r"[a-z]", password):
        feedback.append("Password should include at least one lowercase letter.")
    else:
        score += 1

    
    if not re.search(r"[A-Z]", password):
        feedback.append("Password should include at least one uppercase letter.")
    else:
        score += 1

    
    if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        feedback.append("Password should include at least one special character.")
    else:
        score += 1

    
    if len(password) > 2 and max(Counter(password).values()) > (len(password) // 4):
        feedback.append("Password contains repetitive sequences. Use a mix of different characters.")
    else:
        score += 1

    
    strength_levels = ["Very Weak", "Weak", "Moderate", "Strong", "Very Strong"]
    strength = strength_levels[score]

    return strength, feedback

def main():
    print("Welcome to the Password Strength Checker!")
    password = input("Please enter a password to evaluate: ")
    
    strength, feedback = evaluate_password_strength(password)
    
    print(f"\nPassword Strength: {strength}")
    if feedback:
        print("Suggestions to improve your password:")
        for suggestion in feedback:
            print(f"- {suggestion}")

if __name__ == "__main__":
    main()
