import hashlib
import time
import re
import sys

PASSWORD_FILE = "Passwords.txt"

def validate_password(password):
    # Check password complexity: at least 6 characters, includes a digit and letter.
    if len(password) < 6:
        print("Password too short.")
        return False
    if not re.search(r"[A-Za-z]", password):
        print("Password missing a letter.")
        return False
    if not re.search(r"[0-9]", password):
        print("Password missing a digit.")
        return False
    #if not re.search(r"[@$!%*?&]", password):
    #    print("Password missing a symbol.")
    #    return False
    return True

def save_user(username, password):
    # Save the user credentials in Passwords.txt.
    with open(PASSWORD_FILE, "a") as file:
        file.write(f"{username},{password}\n")

def load_users():
    # Load users from Passwords.txt into a dictionary.
    users = {}
    try:
        with open(PASSWORD_FILE, "r") as file:
            for line in file:
                user, pwd = line.strip().split(',')
                users[user] = pwd
    except FileNotFoundError:
        pass
    return users

def generate_expected_otp(username, password, interval=15):
    # Recreate the OTP to match Device's OTP using username, password, and current 15s interval.
    current_time = int(time.time() // interval)
    data = f"{username}{password}{current_time}".encode()
    #return hashlib.sha256(data).hexdigest()[:6]
    
    # Generate hash and convert to a 6-digit integer OTP
    hash_value = hashlib.sha256(data).hexdigest()
    otp = int(hash_value, 16) % 1000000 # Modulo to get a 6-digit number
    return str(otp).zfill(6) # Ensure OTP is zero-paddded to 6 digits

def main():
    if len(sys.argv) < 3:
        print("Input: python3 connect.py <username> new OR <username> <password> <pin>")
        return
    
    users = load_users()
    username = sys.argv[1]
    mode = sys.argv[2]

    if mode == "new":
        # New user registration
        if username in users:
            print("User already exists. Please try logging in.")
            return
        password = input("Enter a password: ")
        confirm_password = input("Confirm password: ")
        if password != confirm_password:
            print("Passwords do not match.")
            return
        if not validate_password(password):
            print("Password does not meet complexity requirements.")
            return
        save_user(username, password)
        print(f"User {username} registered successfully.")
    else:
        # Existing user login
        if username not in users:
            print("User not found.")
            return
        password, otp = sys.argv[2], sys.argv[3]
        stored_password = users[username]
        if password != stored_password:
            print("Invalid password.")
            return
        expected_otp = generate_expected_otp(username, password)
        if otp == expected_otp:
            print("Authentication successful.")
        else:
            print("OTP has expired.")

if __name__ == "__main__":
    main()
