import time

# Stored credentials
correct_username = "admin"
correct_password = "Secure@123"

# Settings
max_attempts = 3
lock_time = 10  # seconds

attempts = 0

print("=== Login Attempt Control System ===")

while attempts < max_attempts:
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == correct_username and password == correct_password:
        print("\nLogin Successful!")
        break
    else:
        attempts += 1
        remaining = max_attempts - attempts

        print("\nIncorrect username or password.")

        if remaining > 0:
            print(f"Attempts remaining: {remaining}")

if attempts == max_attempts:
    print(f"\nToo many failed attempts.")
    print(f"Access blocked for {lock_time} seconds...")

    time.sleep(lock_time)

    print("You can try logging in again.")
