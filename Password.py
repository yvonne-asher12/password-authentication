import hashlib


# Class 1: PasswordSecurity
class PasswordSecurity:
    
    # Check password strength
    def check_strength(self, password):
        if len(password) < 8:
            print(" Password must be at least 8 characters long.")
            return False
        
        if not any(char.isupper() for char in password):
            print(" Password must contain at least one uppercase letter.")
            return False
        
        if not any(char.islower() for char in password):
            print(" Password must contain at least one lowercase letter.")
            return False
        
        if not any(char.isdigit() for char in password):
            print(" Password must contain at least one number.")
            return False
        
        print(" Password is strong.")
        return True

    # Hash password using SHA-256
    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()



# Class 2: User
class User:
    def __init__(self, username, hashed_password):
        self.username = username
        self.hashed_password = hashed_password



# Class 3: AuthenticationSystem
class AuthenticationSystem:
    
    def __init__(self):
        # Dictionary used for secure storage
        self.users = {}

    # Register new user
    def register(self, username, password):
        security = PasswordSecurity()

        # Input validation
        if not username.strip():
            print(" Username cannot be empty.")
            return
        
        # Check password strength
        if not security.check_strength(password):
            return
        
        # Hash password before storing
        hashed_password = security.hash_password(password)

        # Store user securely (hashed password only)
        self.users[username] = User(username, hashed_password)

        print(" Registration successful.")
        print(" Stored password (hashed):", hashed_password)

    # Login method
    def login(self, username, password):
        security = PasswordSecurity()

        if username not in self.users:
            print(" User not found.")
            return
        
        # Hash entered password
        hashed_input = security.hash_password(password)

        # Compare hashed passwords
        if hashed_input == self.users[username].hashed_password:
            print(" Login successful. Access granted.")
        else:
            print(" Incorrect password. Access denied.")


# Main Program (Interactive Menu)
def main():
    auth_system = AuthenticationSystem()

    while True:
        print("\n===== AUTHENTICATION SYSTEM =====")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Select an option (1-3): ")

        if choice == "1":
            username = input("Enter username: ")
            password = input("Enter password: ")
            auth_system.register(username, password)

        elif choice == "2":
            username = input("Enter username: ")
            password = input("Enter password: ")
            auth_system.login(username, password)

        elif choice == "3":
            print("Exiting system. Goodbye!")
            break

        else:
            print(" Invalid option. Try again.")


# Run program
if __name__ == "__main__":
    main()
