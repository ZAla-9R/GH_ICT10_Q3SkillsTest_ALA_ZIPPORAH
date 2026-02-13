"""
Account Creation System - Grade 10 Python Project
This program validates username and password requirements for account creation.
"""

def verify_account_creation(username, password, confirm_password):
    """
    Main function that verifies all required conditions for account creation.
    
    Args:
        username (str): The username to be checked
        password (str): The password to be checked
        confirm_password (str): Confirmation of the password
    
    Returns:
        dict: A dictionary containing:
            - 'is_valid' (bool): True if all requirements are met, False otherwise
            - 'errors' (list): List of error messages for failed validations
    """
    errors = []
    
    # Validate username
    if not username or len(username) < 7:
        errors.append("Username must contain at least 7 characters")
    
    # Validate password length
    if not password or len(password) < 10:
        errors.append("Password must be at least 10 characters long")
    
    # Validate password contains at least one letter
    if not password or not has_letter(password):
        errors.append("Password must contain at least one letter (a-z, A-Z)")
    
    # Validate password contains at least one number
    if not password or not has_number(password):
        errors.append("Password must contain at least one number (0-9)")
    
    # Validate passwords match
    if password != confirm_password:
        errors.append("Passwords do not match")
    
    # Return results
    return {
        'is_valid': len(errors) == 0,
        'errors': errors
    }


def has_letter(text):
    """
    Helper function to check if a string contains at least one letter.
    
    Args:
        text (str): The string to check
    
    Returns:
        bool: True if string contains a letter, False otherwise
    """
    for character in text:
        if character.isalpha():
            return True
    return False


def has_number(text):
    """
    Helper function to check if a string contains at least one number.
    
    Args:
        text (str): The string to check
    
    Returns:
        bool: True if string contains a number, False otherwise
    """
    for character in text:
        if character.isdigit():
            return True
    return False


def validate_username(username):
    """
    Check if username meets the requirement of at least 7 characters.
    
    Args:
        username (str): The username to validate
    
    Returns:
        bool: True if valid, False otherwise
    """
    return len(username) >= 7


def validate_password(password):
    """
    Check if password meets all requirements:
    - At least 10 characters
    - At least one letter
    - At least one number
    
    Args:
        password (str): The password to validate
    
    Returns:
        bool: True if all requirements are met, False otherwise
    """
    has_min_length = len(password) >= 10
    has_letter_requirement = has_letter(password)
    has_number_requirement = has_number(password)
    
    return has_min_length and has_letter_requirement and has_number_requirement


def display_password_requirements(password):
    """
    Display the status of each password requirement.
    
    Args:
        password (str): The password to check
    """
    print("\n--- Password Requirements Status ---")
    
    # Check length
    is_long_enough = len(password) >= 10
    status = "✓" if is_long_enough else "✗"
    print(f"{status} Minimum 10 characters: {len(password)}/10")
    
    # Check for letter
    has_letter_requirement = has_letter(password)
    status = "✓" if has_letter_requirement else "✗"
    print(f"{status} At least one letter (a-z, A-Z): {'Yes' if has_letter_requirement else 'No'}")
    
    # Check for number
    has_number_requirement = has_number(password)
    status = "✓" if has_number_requirement else "✗"
    print(f"{status} At least one number (0-9): {'Yes' if has_number_requirement else 'No'}")
    
    print()


def main():
    """
    Main function that runs the account creation program.
    Provides an interactive command-line interface.
    """
    print("=" * 50)
    print("ACCOUNT CREATION SYSTEM")
    print("=" * 50)
    print()
    
    # Get username from user
    while True:
        username = input("Enter username (minimum 7 characters): ").strip()
        if validate_username(username):
            print("✓ Username is valid!")
            break
        else:
            print(f"✗ Username must be at least 7 characters. (You entered {len(username)} characters)")
            print()
    
    print()
    
    # Get password from user with requirements display
    while True:
        password = input("Enter password: ").strip()
        
        if password == "":
            print("✗ Password cannot be empty")
            print()
            continue
        
        display_password_requirements(password)
        
        if validate_password(password):
            print("✓ Password is valid!")
            break
        else:
            print("✗ Password does not meet all requirements. Please try again.")
            print()
    
    print()
    
    # Get password confirmation
    while True:
        confirm_password = input("Confirm password: ").strip()
        if confirm_password == password:
            print("✓ Passwords match!")
            break
        else:
            print("✗ Passwords do not match. Please try again.")
            print()
    
    print()
    print("=" * 50)
    
    # Verify all conditions one final time
    result = verify_account_creation(username, password, confirm_password)
    
    if result['is_valid']:
        print("SUCCESS!")
        print("=" * 50)
        print(f"Account created successfully for: {username}")
        print("=" * 50)
    else:
        print("ERROR!")
        print("=" * 50)
        for error in result['errors']:
            print(f"✗ {error}")
        print("=" * 50)


# Run the program if this file is executed directly
if __name__ == "__main__":
    main()
