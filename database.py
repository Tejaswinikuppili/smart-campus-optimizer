import sqlite3
import bcrypt

DB_NAME = "users.db"


# ---------------- DATABASE CONNECTION ----------------

def connect_db():
    return sqlite3.connect(DB_NAME)


# ---------------- CREATE TABLES ----------------

def create_tables():
    conn = connect_db()
    cursor = conn.cursor()

    # Users Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        fullname TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password BLOB NOT NULL,
        role TEXT NOT NULL
    )
    """)

    # Students Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        roll_no TEXT UNIQUE,
        name TEXT,
        branch TEXT,
        year TEXT,
        email TEXT
    )
    """)

    # Faculty Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS faculty(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        faculty_id TEXT UNIQUE,
        name TEXT,
        department TEXT,
        email TEXT
    )
    """)

    conn.commit()
    conn.close()


# ---------------- REGISTER USER ----------------

def register_user(fullname, email, password, role):

    conn = connect_db()
    cursor = conn.cursor()

    hashed_password = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    )

    try:

        cursor.execute(
            """
            INSERT INTO users(fullname,email,password,role)
            VALUES(?,?,?,?)
            """,
            (fullname, email, hashed_password, role)
        )

        conn.commit()
        return True

    except sqlite3.IntegrityError:

        return False

    finally:

        conn.close()


# ---------------- LOGIN USER ----------------

def login_user(email, password):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE email=?",
        (email,)
    )

    user = cursor.fetchone()

    conn.close()

    if user is None:
        return None

    if bcrypt.checkpw(password.encode("utf-8"), user[3]):
        return user

    return None


# ---------------- MAIN ----------------

if __name__ == "__main__":

    create_tables()

    print("✅ Database and tables created successfully.")
