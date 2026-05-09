from database.connection import get_connection

conn = get_connection()
cursor = conn.cursor()

try:
    cursor.execute(
        "ALTER TABLE products ADD COLUMN status VARCHAR(20) DEFAULT 'active'"
    )
    conn.commit()
    print("Column added successfully.")
except Exception as e:
    print(f"Error: {e}")
finally:
    cursor.close()
    conn.close()