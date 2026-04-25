import mysql.connector
from mysql.connector import pooling
import os

db_config = {
    "host": "localhost",
    "user": "root",
    "password": os.getenv('DB_PASSWORD'),
    "database": "my_business"
}

connection_pool = pooling.MySQLConnectionPool(
    pool_name = "my_business_pool",
    pool_size=5,
    **db_config
)

def get_connection():
    return connection_pool.get_connection()

def test_connection():
    try:
        conn = get_connection()
        if conn.is_connected():
            print("Pool working. Connection successful.")
            conn.close()

    except Exception as e:
        print(f"Pool failed: {e}")

if __name__ == "__main__":
    test_connection()                
