import sqlite3

DB_PATH = "database/employee_db.sqlite3"

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

tables = ["employees", "departments"]

for table in tables:
    print(f"\n--- {table.upper()} TABLE ---")

    cursor.execute(f"PRAGMA table_info({table})")

    columns = cursor.fetchall()

    for column in columns:
        print(f"Column: {column[1]} | Type: {column[2]}")

conn.close()