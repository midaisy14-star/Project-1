def check_password_strength(password):
    score = 0
    suggestions = []

    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("- Make it at least 8 characters long")

    if any(char.isupper() for char in password):
        score += 1
    else:
        suggestions.append("- Add uppercase letters")

    if any(char.islower() for char in password):
        score += 1
    else:
        suggestions.append("- Add lowercase letters")

    if any(char.isdigit() for char in password):
        score += 1
    else:
        suggestions.append("- Include numbers")

    if any(char in "!@#$%^&*()" for char in password):
        score += 1
    else:
        suggestions.append("- Add special characters")

    if score <= 2:
        strength = "Weak ❌"
    elif score <= 4:
        strength = "Medium ⚠️"
    else:
        strength = "Strong ✅"

    return strength, suggestions