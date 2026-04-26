from database import get_connection
import mysql.connector

class SaleModel():
    def add_sale(self, product_id, customer_id, user_id, quantity_sold, payment_mode):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            conn.rollback() #Clear any lingering transaction from the pool

            # Check if product exists 
            cursor.execute("SELECT * FROM products WHERE product_id = %s", (product_id,))
            product = cursor.fetchone()
            if product is None:
                print("The product does not exist")
                return
            # Check if product stock is enough
            if product["quantity_in_stock"] < quantity_sold:
                print(f"Insufficient stock. You have only {product['quantity_in_stock']} {product['unit']} available") 
                return
            
            # Calculate new stock
            new_quantity = product['quantity_in_stock'] - quantity_sold

            # Start transaction
            conn.autocommit = False

            # Reord the sale
            sale_query = """
                    INSERT INTO sales (product_id, customer_id, user_id, quantity_sold, payment_mode) 
                    VALUES (%s, %s, %s, %s, %s)  
            """
            cursor.execute(sale_query, (product_id, customer_id, user_id, quantity_sold, payment_mode))
            cursor.execute(
                "UPDATE products SET quantity_in_stock = %s WHERE product_id = %s", (new_quantity, product_id,))
            
            conn.commit()
            print(f"Sale recorded. {quantity_sold} {product['unit']} of {product['name']} sold")

        except Exception as e:
            conn.rollback()
            print(f"Sale failed. \nERROR: {e}")  
        finally:
            cursor.close()
            conn.close()

    def get_all_sales(self):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM sales")
        sales = cursor.fetchall()
        cursor.close()
        conn.close()
        for sale in sales:
            print("\n\nSale Details:")
            for key, value in sale.items():
                print(f"{key}----{value}")            

if __name__ == '__main__':
    model = SaleModel()
    
    sales = model.add_sale(15, 2, 16, 29, 'M-Pesa')
    print(sales)