import re

def check_password_strength(password):
    if len(password) < 8:
        return False
    if not re.search(r'[A-Z]', password):
        return False
    if not re.search(r'[a-z]', password):
        return False
    if not re.search(r'\d', password):
        return False
    if not re.search(r'[!@#$%^&*()_\-+=]', password):
        return False
    return True

def main():
    password = input("Enter your password: ")
    if check_password_strength(password):
        print("✅ Your password is strong.")
    else:
        print("❌ Your password is weak. Please make sure it:")
        print("- Is at least 8 characters long")
        print("- Contains both uppercase and lowercase letters")
        print("- Has at least one number (0-9)")
        print("- Includes at least one special character (!@#$%^&*()-_+=)")

if __name__ == "__main__":
    main()
