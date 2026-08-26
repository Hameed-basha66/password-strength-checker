from getpass import getpass


COMMON_PASSWORDS = {
    "password",
    "123456",
    "12345678",
    "qwerty",
    "admin",
    "letmein",
    "welcome",
    "password123",
    "qwerty123",
}


def analyze_password(password):
    checks = {
        "Length (12+)": len(password) >= 12,
        "Uppercase": any(c.isupper() for c in password),
        "Lowercase": any(c.islower() for c in password),
        "Number": any(c.isdigit() for c in password),
        "Special character": any(not c.isalnum() for c in password),
    }

    is_common = password.casefold() in COMMON_PASSWORDS

    score = sum(checks.values()) * 20

    if is_common:
        score = 0

    return checks, score, is_common


def get_rating(score):
    if score < 60:
        return "Weak"
    elif score < 80:
        return "Medium"
    return "Strong"


def generate_recommendations(checks, is_common):
    recommendations = []

    for requirement, passed in checks.items():
        if not passed:
            recommendations.append(f"Improve: {requirement}")

    if is_common:
        recommendations.append("Avoid using common passwords")

    return recommendations

def main():
    password = getpass("Enter your password: ")

    checks, score, is_common = analyze_password(password)
    rating = get_rating(score)
    recommendations = generate_recommendations(checks, is_common)

    print("\n--- Password Security Report ---")

    for requirement, passed in checks.items():
        status = "✓" if passed else "✗"
        print(f"{requirement:<20} {status}")

    print(f"\nSecurity Score: {score}/100")
    print(f"Rating: {rating}")

    if recommendations:
        print("\nRecommendations:")
        for recommendation in recommendations:
            print(f"- {recommendation}")
    else:
        print("\nNo recommendations. Great job!")


if __name__ == "__main__":
    main()