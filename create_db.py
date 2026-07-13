import sqlite3

connection = sqlite3.connect("cafeteria.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS foods (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    price REAL NOT NULL,
    category TEXT NOT NULL,
    image TEXT NOT NULL,
    description TEXT NOT NULL
)
""")

connection.commit()

connection.close()

print("Database created successfully!")