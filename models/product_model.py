from database.connection import get_connection
import mysql.connector
from models.base_model import BaseModel

class ProductModel(BaseModel):
    # Adding a product details in Products table
    def add(self, **kwargs):
        name = kwargs.get('name')
        category = kwargs.get('category')
        buying_price = kwargs.get('buying_price')
        selling_price = kwargs.get('selling_price')
        quantity_in_stock = kwargs.get('quantity_in_stock')
        unit = kwargs.get('unit')

        conn = get_connection()  
        cursor = conn.cursor()
        
        try:
            query = """
                INSERT INTO Products (name, category, buying_price, selling_price, quantity_in_stock, unit)
                VALUES (%s, %s, %s, %s, %s, %s)
            """
            values = (name, category, buying_price, selling_price, quantity_in_stock, unit)

            cursor.execute(query, values)
            conn.commit()
            return True
        except mysql.connector.IntegrityError:
            print("SQL connector error")
            return False
        except Exception as e:
            print(f"ERROR: {e}")
            return False
        finally:
            cursor.close()
            conn.close()

    def get_by_id(self, product_id):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            query = """
                SELECT product_id, name, category, buying_price,
                selling_price, quantity_in_stock, unit FROM products
                WHERE product_id = %s
            """
            cursor.execute(query, (product_id,))
            return cursor.fetchone()
        except Exception as e:
            print(f"ERROR: {e}")
            return None
        finally: 
            cursor.close()
            conn.close()
        

    def get_all(self):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("""
                SELECT product_id, name, category, buying_price,
                selling_price, quantity_in_stock, unit FROM products                      
            """)
            return cursor.fetchall()
        except Exception:
            return []
        finally:    
            cursor.close()
            conn.close()
        
    
    def get_by_name(self, name: str):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            query = """
                SELECT product_id, name, category, buying_price,
                selling_price, quantity_in_stock, unit  FROM products
                WHERE name = %s
                """
            cursor.execute(query, (name,))
            return cursor.fetchone()
        except Exception:
            return None
        finally:
            cursor.close()
            conn.close()
        
    
    def update(self, id: int, **kwargs):
        conn = get_connection()
        cursor = conn.cursor()
        try:
            fields = ", ".join(
                f"{key} = %s" for key in kwargs.keys()
            )
            values = list(kwargs.values()) + [id]
            cursor.execute(
                f"UPDATE products SET {fields} "
                f"WHERE product_id = %s", values
            )
            conn.commit()
            return True
        except Exception:
            return False
        finally:
            cursor.close()
            conn.close()

    def delete(self, product_id):
        conn = get_connection()
        cursor = conn.cursor()
        query = "DELETE FROM Products WHERE product_id = %s"
        cursor.execute(query, (product_id,))
        conn.commit()
        cursor.close()
        conn.close()
        print(f"Product ID {product_id} has been successfully deleted")
                

if __name__ == "__main__":
    model = ProductModel()

    my_product = model.get_by_id(11)
    print(my_product)