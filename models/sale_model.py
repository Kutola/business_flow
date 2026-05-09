from database.connection import get_connection
from models.base_model import BaseModel


class SaleModel(BaseModel):
    def add(self, **kwargs):
        """
        Pure database operation
        Receives validated data from service layer.
        Executes atomic transaction.
        Returns True on success, False on failure
        """
        product_id = kwargs.get('product_id')
        customer_id = kwargs.get('customer_id')
        user_id = kwargs.get('user_id')
        quantity_sold = kwargs.get('quantity_sold')
        payment_mode = kwargs.get('payment_mode')
        new_quantity = kwargs.get('new_quantity')

        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            conn.rollback()
            conn.autocommit = False
            # Reord the sale
            sale_query = """
                    INSERT INTO sales (product_id, customer_id, user_id, quantity_sold, payment_mode) 
                    VALUES (%s, %s, %s, %s, %s)  
            """
            cursor.execute(sale_query, (product_id, customer_id, user_id, quantity_sold, payment_mode))
            
            # Update stock
            stock_query = """
                UPDATE products SET quantity_in_stock = %s
                WHERE product_id = %s
            """
            cursor.execute(stock_query, (new_quantity, product_id))

            conn.commit()
            return True
            
        except Exception as e:
            conn.rollback()
            return False 
        finally:
            cursor.close()
            conn.close()
            
    
    def get_all(self):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM sales")
            return cursor.fetchall()
        except Exception:
            return []
        finally:    
            cursor.close()
            conn.close()

    def get_by_id(self, id: int):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM sales WHERE sale_id = %s", (id,))
            return cursor.fetchone()
        except Exception as e:
            return None
        finally:
            cursor.close()
            conn.close()

    def update(self, id: int):
        # Sales are immutable - you never edit sale record
        # This satisfies base model contract but intentionally does nothing
        raise NotImplementedError("Sales cannot be modified after recording.")
    
    def delete(self, id: int):
        # Sales are immutable - you never delete sale record
        raise NotImplementedError("Sales cannot be deleted. Use credit notes instead.")
                            
    