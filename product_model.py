from database import get_connection
import mysql.connector

class ProductModel:
    # Adding a product details in Products table
    def add_product(self, name, category, buying_price, selling_price, quantity_in_stock, unit):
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
            print(f"Product '{name}' added successfully.")
        except mysql.connector.IntegrityError:
            print(f"Error: Product '{name}' already exits.")
        except Exception as e:
            print(f"Unexpected error: {e}")
        finally:
            cursor.close()
            conn.close()
    
    def get_all_products(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM Products")
        products = cursor.fetchall()
        cursor.close()
        conn.close()
        return products
    
    def get_product_by_name(self, name):
        conn = get_connection()
        cursor = conn.cursor()
        query = "SELECT * FROM products WHERE name = %s"
        cursor.execute(query, (name,))
        product = cursor.fetchall()
        cursor.close()
        conn.close()
        return product
    
    def update_stock(self, product_id, new_quantity):
        conn = get_connection()
        cursor = conn.cursor()
        query = "UPDATE Products SET quantity_in_stock = %s WHERE product_id = %s"
        cursor.execute(query, (new_quantity, product_id))
        conn.commit()
        cursor.close()
        conn.close()
        print(f"Stock updated for product ID {product_id}.")

    def delete_product(self, product_id):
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

    my_product = model.delete_product(3)
    print(my_product)