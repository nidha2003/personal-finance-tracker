import sqlite3

DB_FILE = "finance.db"

def connect_db():
    return sqlite3.connect(DB_FILE)

def create_table():
    db = connect_db()
    cursor = db.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category TEXT,
            amount REAL,
            date TEXT
        )
    """)
    db.commit()
    db.close()

def add_expense(category, amount, date):
    db = connect_db()
    cursor = db.cursor()
    cursor.execute("INSERT INTO expenses(category, amount, date) VALUES (?, ?, ?)",
                   (category, amount, date))
    db.commit()
    db.close()

def fetch_expenses():
    db = connect_db()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM expenses ORDER BY date DESC")
    rows = cursor.fetchall()
    db.close()
    return rows