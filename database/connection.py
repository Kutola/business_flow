import mysql.connector
from mysql.connector import pooling
from config import Config

db_config = {
    "host": Config.DB_HOST,
    "user": Config.DB_USER,
    "password": Config.DB_PASSWORD,
    "database": Config.DB_NAME
}

connection_pool = pooling.MySQLConnectionPool(
    pool_name = Config.POOL_NAME,
    pool_size=Config.DB_POOL_SIZE,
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
