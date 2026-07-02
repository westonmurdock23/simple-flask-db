import sqlite3
import logging
from pathlib import Path

logging.basicConfig(level=logging.INFO)


def main():
    Path("data").mkdir(exist_ok=True)
    conn = sqlite3.connect("data/database.db")
    cursor = conn.cursor()

    # Create the table if it doesn't exist
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS sales (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        product TEXT,
        amount REAL,
        date DATE
    )
    """)

    # Upsert sample data
    cursor.execute("""
    DELETE FROM sales
    WHERE product IN ('Laptop', 'Mouse', 'Keyboard')
    AND amount IN (1200, 25, 75)
    AND date IN ('2026-02-20', '2026-02-21')
    """)
    data = [
        ('Laptop', 1200, '2026-02-20'),
        ('Mouse', 25, '2026-02-21'),
        ('Keyboard', 75, '2026-02-21')
    ]
    cursor.executemany("""
    INSERT INTO sales (product, amount, date) VALUES (?, ?, ?)
    """, data)

    conn.commit()
    conn.close()

    logging.info("Database created!")


if __name__ == "__main__":
    main()
