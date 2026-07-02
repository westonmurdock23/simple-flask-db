from flask import Flask, jsonify, request
import sqlite3
import logging
from src.create_db import main as create_db

logging.basicConfig(level=logging.INFO)

app = Flask(__name__)


# Check to ensure the database and sales table exist, create if not
def check_db():
    try:
        conn = sqlite3.connect("data/database.db")
        cursor = conn.cursor()
        # Check if the sales table exists
        cursor.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name='sales'"
        )
        if cursor.fetchone() is None:
            conn.close()
            logging.info("Sales table not found. Creating database...")
            create_db()
        else:
            logging.info("Database and sales table exist.")
            conn.close()
    except sqlite3.Error as e:
        logging.info(f"Database error: {e}. Creating database...")
        create_db()


# Connect to the database
def get_db_connection():
    check_db() # Ensure database is ready before connecting
    conn = sqlite3.connect("data/database.db")
    conn.row_factory = sqlite3.Row
    return conn


# Home route
@app.route("/")
def home():
    return "Sales API is running"


# Get all sales
@app.route("/sales", methods=["GET"])
def get_sales():
    conn = get_db_connection()
    sales = conn.execute("SELECT * FROM sales").fetchall()
    conn.close()

    return jsonify([dict(row) for row in sales])


# Get sales by date
@app.route("/sales/<date>", methods=["GET"])
def get_sales_by_date(date):
    conn = get_db_connection()
    sales = conn.execute(
        "SELECT * FROM sales WHERE date = ?", (date,)
    ).fetchall()
    conn.close()

    return jsonify([dict(row) for row in sales])


# Get total revenue
@app.route("/revenue", methods=["GET"])
def get_revenue():
    conn = get_db_connection()
    result = conn.execute(
        "SELECT SUM(amount) as total_revenue FROM sales"
    ).fetchone()
    conn.close()

    return jsonify(dict(result))


# Add new sale
@app.route("/sales", methods=["POST"])
def add_sale():
    new_sale = request.get_json(silent=True) or {}
    required_fields = ("product", "amount", "date")
    missing_fields = [field for field in required_fields if field not in new_sale]

    if missing_fields:
        return jsonify({"error": f"Missing required fields: {', '.join(missing_fields)}"}), 400

    product = new_sale["product"]
    date = new_sale["date"]
    try:
        amount = float(new_sale["amount"])
    except (TypeError, ValueError):
        return jsonify({"error": "amount must be numeric"}), 400

    conn = get_db_connection()
    conn.execute(
        "INSERT INTO sales (product, amount, date) VALUES (?, ?, ?)",
        (product, amount, date)
    )
    conn.commit()
    conn.close()

    return {"message": "Sale added successfully"}


def main():
    app.run(debug=True)


if __name__ == "__main__":
    main()
