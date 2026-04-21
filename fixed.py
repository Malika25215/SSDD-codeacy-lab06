import os
import secrets
import sqlite3

# Fix 1: Hardcoded credentials removed - Environment variable use kiya
DB_PASSWORD = os.environ.get('DB_PASSWORD', 'default_dev_password')

def get_user(username):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    # Fix 2: SQL Injection fixed - Parameterized query
    query = "SELECT * FROM users WHERE username = ?"
    cursor.execute(query, (username,))

    return cursor.fetchall()

def generate_token():
    # Fix 3: Secure random number using secrets module
    return str(secrets.randbelow(900000) + 100000)

# Fix 4: Unused variable removed

# Test calls (optional - comment out if not needed)
if __name__ == "__main__":
    print(get_user('admin'))
    print(generate_token())
