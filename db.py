import sqlite3
import bcrypt
import re

def get_connection():
    return sqlite3.connect("finance.db", check_same_thread=False)

def create_user(data):
    conn = get_connection()
    cur = conn.cursor()

    email, dob, salary, occupation, fname, lname, password = data

    # Hash password
    hashed_pw = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

    cur.execute("""
        INSERT INTO User (Email, DoB, Salary, Occupation, Fname, Lname, Password)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (email, dob, salary, occupation, fname, lname, hashed_pw))

    conn.commit()
    conn.close()

def authenticate(email, password):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT UserId, Password FROM User WHERE Email=?
    """, (email,))
    user = cur.fetchone()

    conn.close()

    # Case 1: User not found
    if user is None:
        return "NO_USER"

    user_id, stored_hash = user

    # Case 2: Wrong password
    if not bcrypt.checkpw(password.encode(), stored_hash):
        return "WRONG_PASSWORD"

    # Case 3: Success
    return user_id

def user_exists(user_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT 1 FROM User WHERE UserId = ?", (user_id,))
    exists = cur.fetchone() is not None
    conn.close()
    return exists

def validate_password(password: str):
    """
    Validates password strength.

    Returns:
        (True, "OK") if valid
        (False, "error message") if invalid
    """

    if len(password) < 8:
        return False, "Password must be at least 8 characters long"

    if not re.search(r"[A-Z]", password):
        return False, "Password must contain at least one uppercase letter"

    if not re.search(r"[0-9]", password):
        return False, "Password must contain at least one number"

    if not re.search(r"[!@#$%^&*(),.?\":{}|<>_\-+=/\\]", password):
        return False, "Password must contain at least one special character"

    return True, "Password is valid"