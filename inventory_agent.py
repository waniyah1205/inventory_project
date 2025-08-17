# inventory_agent.py
import sqlite3

class InventoryAgent:
    def __init__(self, db_name="inventory.db"):
        self.db_name = db_name
        self._create_table()

    def _create_table(self):
        conn = sqlite3.connect(self.db_name)
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS inventory (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                qty INTEGER NOT NULL,
                price REAL NOT NULL
            )
        """)
        conn.commit()
        conn.close()

    def add_item(self, name, qty, price):
        conn = sqlite3.connect(self.db_name)
        cur = conn.cursor()
        cur.execute("INSERT INTO inventory (name, qty, price) VALUES (?, ?, ?)", (name, qty, price))
        conn.commit()
        conn.close()
        return f"✅ Added {qty} {name}(s) at ${price} each."

    def update_item(self, item_id, qty=None, price=None):
        conn = sqlite3.connect(self.db_name)
        cur = conn.cursor()
        if qty is not None:
            cur.execute("UPDATE inventory SET qty=? WHERE id=?", (qty, item_id))
        if price is not None:
            cur.execute("UPDATE inventory SET price=? WHERE id=?", (price, item_id))
        conn.commit()
        conn.close()
        return f"✅ Updated item {item_id}."

    def delete_item(self, item_id):
        conn = sqlite3.connect(self.db_name)
        cur = conn.cursor()
        cur.execute("DELETE FROM inventory WHERE id=?", (item_id,))
        conn.commit()
        conn.close()
        return f"🗑️ Deleted item {item_id}."

    def list_items(self):
        conn = sqlite3.connect(self.db_name)
        cur = conn.cursor()
        cur.execute("SELECT * FROM inventory")
        rows = cur.fetchall()
        conn.close()
        return rows
