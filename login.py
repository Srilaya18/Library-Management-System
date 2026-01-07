users = {
    "admin": "admin123",
    "student": "stud123"
}

def login():
    print("\n--- Login ---")
    username = input("Username: ")
    password = input("Password: ")

    if username in users and users[username] == password:
        print("✅ Login successful!")
    else:
        print("❌ Invalid credentials!")

#New Line
print("Login Done!")