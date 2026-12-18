# vulnerable_login.py
# WARNING: This code is VULNERABLE - Do NOT use in real apps
# Task 3 - Secure Coding Review

import sqlite3

def login(username, password):
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    # VULNERABLE: User input is pasted directly into SQL query
    query = "SELECT * FROM users WHERE username = '" + username + "' AND password = '" + password + "'"
    print("Running query:", query)

    cursor.execute(query)
    result = cursor.fetchone()

    if result:
        print("Login SUCCESS! Welcome,", username)
        return True
    else:
        print("Login FAILED!")
        return False

    conn.close()

print("--- Normal login ---")
login("admin", "1234")

print("\n--- Hacker attack ---")
login("admin", "' OR '1'='1")
