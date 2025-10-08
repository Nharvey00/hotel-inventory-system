# usage.py
import db
import items
from datetime import datetime

def log_usage(item_id, user_id, quantity_used, purpose=None):
    """
    Log usage and subtract from items.quantity.
    Validates that sufficient stock exists before logging usage.
    """
    # First, check if we have enough stock
    cur, conn = db.get_cursor(dictionary=True)
    cur.execute("SELECT name, quantity FROM items WHERE item_id=%s", (item_id,))
    item = cur.fetchone()
    cur.close()
    conn.close()
    
    if not item:
        raise ValueError("Item not found")
    
    if item['quantity'] < quantity_used:
        raise ValueError(f"Insufficient stock! Available: {item['quantity']} units, Requested: {quantity_used} units")
    
    # Log the usage
    cur, conn = db.get_cursor()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    sql = "INSERT INTO `usage` (item_id, user_id, quantity_used, date_used, purpose) VALUES (%s, %s, %s, %s, %s)"
    cur.execute(sql, (item_id, user_id, quantity_used, now, purpose))
    conn.commit()
    cur.close()
    conn.close()

    # Subtract from items (negative delta)
    items.adjust_quantity(item_id, -abs(quantity_used))