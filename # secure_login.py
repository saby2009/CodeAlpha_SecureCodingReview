# secure_login.py
# FIXED version - Secure against SQL Injection
# Task 3 - Secure Coding Review

import sqlite3
import hashlib

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def login(username, password):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    # FIXED: Use ? placeholders, never paste user input into query
    query = "SELECT * FROM users WHERE username = ? AND password = ?"
    hashed = hash_password(password)

    cursor.execute(query, (username, hashed))
    result = cursor.fetchone()

    if result:
        print("Login SUCCESS! Welcome,", username)
        return True
    else:
        print("Invalid login")
        return False

    conn.close()

print("--- Normal login ---")
login("admin", "1234")

print("\n--- Hacker attack blocked ---")
login("admin", "' OR '1'='1")
