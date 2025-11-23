# create_users.py
import bcrypt
from database import db_cursor

# --- List of users to create ---
users = [
    {"username": "admin", "email": "admin@example.com", "password": "admin123", "role": "admin"},  # existing admin
    {"username": "admin2", "email": "admin2@example.com", "password": "admin234", "role": "admin"},  # new admin
    {"username": "user1", "email": "user1@example.com", "password": "user123", "role": "user"},
    # Add more users here if needed
]

# --- Loop through each user and create in database ---
for user in users:
    # Generate bcrypt hash
    hashed_password = bcrypt.hashpw(user["password"].encode("utf-8"), bcrypt.gensalt(12)).decode("utf-8")
    
    with db_cursor() as cursor:
        # Delete old user if exists
        cursor.execute("DELETE FROM users WHERE email = %s", (user["email"],))
        
        # Insert new user
        cursor.execute(
            "INSERT INTO users (username, email, password_hash, role) VALUES (%s, %s, %s, %s)",
            (user["username"], user["email"], hashed_password, user["role"])
        )
    
    print(f"✅ User '{user['email']}' created successfully!")
    print(f"Username: {user['username']}")
    print(f"Password: {user['password']}")
    print(f"Role: {user['role']}\n")
