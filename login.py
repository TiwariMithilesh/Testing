# Simple Python Login System (Console)

# Predefined username and password
USERNAME = "admin"
PASSWORD = "password123"

def login():
    print("==== Login System ====")
    username = input("Enter username: ")
    password = input("Enter password: ")

    if username == USERNAME and password == PASSWORD:
        print("✅ Login successful! Welcome,", username)
    else:
        print("❌ Invalid username or password. Try again.")

if __name__ == "__main__":
    login()
