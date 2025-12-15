import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'canteen.db')

def get_connection():
    return sqlite3.connect(DB_PATH)

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    
    # 1. Menu Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS menu (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            price REAL NOT NULL
        )
    """)
    
    # 2. Orders Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_name TEXT,
            total_amount REAL
        )
    """)
    
    # 3. Order Items Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS order_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER,
            menu_id INTEGER,
            quantity INTEGER,
            FOREIGN KEY(order_id) REFERENCES orders(id),
            FOREIGN KEY(menu_id) REFERENCES menu(id)
        )
    """)
    
    # Seed initial data if empty
    cursor.execute("SELECT count(*) FROM menu")
    if cursor.fetchone()[0] == 0:
        cursor.executemany("INSERT INTO menu (name, price) VALUES (?, ?)", [
            ("Masala Chai", 10),
            ("Filter Coffee", 15),
            ("Samosa", 12),
            ("Veg Sandwich", 30),
            ("Maggi", 25)
        ])
        print("Initialized database with default menu.")
        
    conn.commit()
    conn.close()

def get_menu():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, price FROM menu")
    items = [{"id": row[0], "name": row[1], "price": row[2]} for row in cursor.fetchall()]
    conn.close()
    return items

def create_order(customer_name, items):
    # items is a list of {'menu_id': 1, 'quantity': 2}
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        # Calculate total (simplified for Hackathon speed: trust frontend or fetch prices again)
        # Better approach: Fetch prices from DB to be secure.
        total = 0
        for item in items:
            cursor.execute("SELECT price FROM menu WHERE id = ?", (item['menu_id'],))
            price = cursor.fetchone()[0]
            total += price * item['quantity']

        # Insert Order
        cursor.execute("INSERT INTO orders (customer_name, total_amount) VALUES (?, ?)", (customer_name, total))
        order_id = cursor.lastrowid
        
        # Insert Order Items
        for item in items:
            cursor.execute("INSERT INTO order_items (order_id, menu_id, quantity) VALUES (?, ?, ?)", 
                           (order_id, item['menu_id'], item['quantity']))
        
        conn.commit()
        return {"order_id": order_id, "status": "success", "total": total}
        
    except Exception as e:
        conn.rollback()
        return {"status": "error", "message": str(e)}
    finally:
        conn.close()

# Initialize DB when this module is imported (simple approach for prototype)
init_db()
