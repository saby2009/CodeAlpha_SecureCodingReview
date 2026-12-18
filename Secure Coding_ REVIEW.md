# Secure Coding Review - Task 3

## 1. Vulnerability Found
SQL Injection in login function.

## 2. Location
File: vulnerable_login.py
Function: login(username, password)

Vulnerable code:
```python
query = "SELECT * FROM users WHERE username = '" + username + "' AND password = '" + password + "'"
cursor. Execute(query)

How hacker exploits it
' OR '1'='1

impact
can steal
can by pass all authentication
attacker can log in with out password

fix applied

query = "SELECT * FROM users WHERE username = ? AND password = ?"
cursor. Execute(query, (username, hashed))

 conclusion
never trust user input 


