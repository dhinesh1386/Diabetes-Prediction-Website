import sqlite3
import os
from werkzeug.security import generate_password_hash

DATABASE_PATH = "diabetes.db"

def initialize_database():
    print("Initializing SQLite database...")
    
    # Remove existing database for a clean start if needed (or keep it)
    if os.path.exists(DATABASE_PATH):
        print(f"Database {DATABASE_PATH} already exists. Verifying tables...")
        
    conn = sqlite3.connect(DATABASE_PATH)
    cursor = conn.cursor()
    
    # Create Users Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        role TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)
    
    # Create Predictions Table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS predictions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        patient_name TEXT NOT NULL,
        pregnancies INTEGER NOT NULL,
        glucose REAL NOT NULL,
        blood_pressure REAL NOT NULL,
        skin_thickness REAL NOT NULL,
        insulin REAL NOT NULL,
        bmi REAL NOT NULL,
        dpf REAL NOT NULL,
        age INTEGER NOT NULL,
        prediction TEXT NOT NULL,
        probability REAL NOT NULL,
        risk_score REAL NOT NULL,
        risk_category TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE SET NULL
    )
    """)
    
    # Seed default users if they don't exist
    admin_pw_hash = generate_password_hash("admin123")
    user_pw_hash = generate_password_hash("user123")
    
    try:
        cursor.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)", ("admin", admin_pw_hash, "admin"))
        print("Admin user created successfully (username: 'admin', password: 'admin123')")
    except sqlite3.IntegrityError:
        print("Admin user already exists.")
        
    try:
        cursor.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)", ("user", user_pw_hash, "user"))
        print("Regular user created successfully (username: 'user', password: 'user123')")
    except sqlite3.IntegrityError:
        print("Regular user already exists.")
        
    conn.commit()
    conn.close()
    print("Database initialization completed successfully.")

if __name__ == "__main__":
    initialize_database()
