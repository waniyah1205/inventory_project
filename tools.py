import sqlite3
from agents import function_tool
import zon
from db import get_db

@function_tool
def get_stock(sku: str) -> str:
    ok, err = zon.string().min(1).safe_validate(sku)
    if not ok:
        return f"Invalid SKU: {err}"
    conn = get_db()
    row = conn.execute("SELECT * FROM products WHERE sku=?", (sku,)).fetchone()
    conn.close()
    if not row:
        return f"Product with SKU {sku} not found."
    return f"{row['name']} (SKU: {row['sku']}) has {row['stock']} units in stock."

@function_tool
def list_low_stock() -> list[dict] | str:
    conn = get_db()
    rows = conn.execute("SELECT * FROM products WHERE stock < 15").fetchall()
    conn.close()
    if not rows:
        return "All products sufficiently stocked."
    return [dict(row) for row in rows]

@function_tool
def add_product(sku: str, name: str, stock: int) -> str:
    if not zon.string().min(1).safe_validate(sku)[0]:
        return "Invalid SKU."
    if not zon.string().min(1).safe_validate(name)[0]:
        return "Invalid name."
    if not isinstance(stock, int) or stock < 0:
        return "Stock must be a non-negative integer."

    conn = get_db()
    try:
        conn.execute("INSERT INTO products (sku, name, stock) VALUES (?, ?, ?)", (sku, name, stock))
        conn.commit()
        return f"Product {name} (SKU: {sku}) added with stock {stock}."
    except sqlite3.IntegrityError:
        return f"Product with SKU {sku} already exists."
    finally:
        conn.close()

@function_tool
def update_stock(sku: str, new_stock: int) -> str:
    if not isinstance(new_stock, int) or new_stock < 0:
        return "Stock must be a non-negative integer."
    conn = get_db()
    cur = conn.execute("UPDATE products SET stock=? WHERE sku=?", (new_stock, sku))
    conn.commit()
    count = cur.rowcount
    conn.close()
    return f"Stock updated for {sku} to {new_stock}." if count else f"Product {sku} not found."

@function_tool
def delete_product(sku: str) -> str:
    conn = get_db()
    cur = conn.execute("DELETE FROM products WHERE sku=?", (sku,))
    conn.commit()
    count = cur.rowcount
    conn.close()
    return f"Product {sku} deleted." if count else f"Product {sku} not found."
