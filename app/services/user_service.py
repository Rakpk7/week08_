import bcrypt
from pathlib import Path
from app.data.users import insert_user, get_user_by_username, user_exists
from app.data.db import get_connection


# -----------------------------
# Register New User
# -----------------------------
def register_user(username, password, role="user"):
    """
    Register a new user with bcrypt password hashing.
    """
    if user_exists(username):
        return False, f"Username '{username}' already exists."

    # Hash password
    password_hash = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")

    # Insert into DB
    insert_user(username, password_hash, role)
    return True, f"User '{username}' registered successfully."


# -----------------------------
# Login User
# -----------------------------
def login_user(username, password):
    """
    Validate login using bcrypt.
    """
    row = get_user_by_username(username)
    if not row:
        return False, "Username not found."

    stored_hash = row[2]  # password_hash column

    if bcrypt.checkpw(password.encode("utf-8"), stored_hash.encode("utf-8")):
        return True, f"Login successful. Welcome {username}!"
    else:
        return False, "Incorrect password."


# -----------------------------
# Migrate users from Week 7 txt
# -----------------------------
def migrate_users_from_file(filepath="DATA/users.txt"):
    """
    Move users from Week 7 users.txt into the database.
    """
    file_path = Path(filepath)
    if not file_path.exists():
        print("⚠️ No users.txt found. Skipping migration.")
        return 0

    conn = get_connection()
    cursor = conn.cursor()

    migrated = 0

    with open(file_path, "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue

            parts = line.split(",")

            if len(parts) < 2:
                continue

            username = parts[0]
            password_hash = parts[1]

            # Avoid duplicates
            cursor.execute("""
                INSERT OR IGNORE INTO users (username, password_hash, role)
                VALUES (?, ?, 'user')
            """, (username, password_hash))

            if cursor.rowcount > 0:
                migrated += 1

    conn.commit()
    conn.close()

    print(f" Migrated {migrated} user(s) from users.txt")
    return migrated