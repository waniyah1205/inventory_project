import sqlite3

def get_db():
    conn = sqlite3.connect("inventory.db")
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sku TEXT UNIQUE,
            name TEXT,
            stock INTEGER
        )
        """
    )
    conn.commit()
    conn.close()

def seed_db():
    conn = get_db()
    conn.executemany(
        "INSERT OR IGNORE INTO products (sku, name, stock) VALUES (?, ?, ?)",
        [
            ("SKU123", "Laptop", 10),
            ("SKU456", "Keyboard", 25),
            ("SKU789", "Mouse", 50),
        ],
    )
    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
    seed_db()
    print("Database initialized and seeded.")
