import sqlite3
from datetime import datetime
import jdatetime

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE,
    price REAL,
    quantity INTEGER,
    exp TEXT
)
""")
conn.commit()

def add_product(product):
    try:
        cursor.execute(
            "INSERT INTO products (name, price, quantity, exp) VALUES (?, ?, ?, ?)",
            (product["name"], product["price"], product["quantity"], product["exp"])
        )
        conn.commit()
    except sqlite3.IntegrityError:
        raise Exception("محصول قبلاً وجود دارد")

def edit_product(name, new_data):
    cursor.execute("""
    UPDATE products 
    SET price=?, quantity=?, exp=? 
    WHERE name=?
    """, (new_data["price"], new_data["quantity"], new_data["exp"], name))
    conn.commit()
    return cursor.rowcount > 0

def delete_product(name):
    cursor.execute("DELETE FROM products WHERE name=?", (name,))
    conn.commit()
    return cursor.rowcount > 0

def get_all_products():
    cursor.execute("SELECT name, price, quantity, exp FROM products")
    return cursor.fetchall()

def count_products():
    cursor.execute("SELECT COUNT(*) FROM products")
    return cursor.fetchone()[0]

def low_stock_products():
    cursor.execute("SELECT name, price, quantity, exp FROM products WHERE quantity < 5")
    return cursor.fetchall()

def near_exp_products():
    today_gregorian = datetime.now().date()
    cursor.execute("SELECT name, price, quantity, exp FROM products")
    result = []
    for row in cursor.fetchall():
        name, price, quantity, exp = row
        try:
            jy, jm, jd = map(int, exp.split("-"))
            exp_gregorian = jdatetime.date(jy, jm, jd).togregorian()
            days_left = (exp_gregorian - today_gregorian).days
            if 0 <= days_left <= 3:
                result.append((name, price, quantity, exp))
        except:
            continue
    return result
