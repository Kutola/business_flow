from database.connection import get_connection
import mysql.connector
from models.base_model import BaseModel

class CustomerModel(BaseModel):
    def add(self, **kwargs):
        name = kwargs.get('name')
        phone = kwargs.get('phone')
        status = kwargs.get('status')
        
        conn = get_connection()
        cursor = conn.cursor()
        try:
            query = """
                INSERT INTO customers(name, phone, status)
                VALUES (%s, %s, %s)
            """
            values = (name, phone, status)
            cursor.execute(query, values)
            conn.commit()
            return True
        except mysql.connector.IntegrityError:
            return False
        except Exception as e:
            return False
        finally:
            cursor.close()
            conn.close()

    def get_all(self):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM customers")
            return cursor.fetchall()
        except Exception:
            return []
        finally:
            cursor.close()
            conn.close()

    def get_by_id(self, customer_id):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            query = 'SELECT * FROM customers WHERE customer_id = %s'
            cursor.execute(query, (customer_id,))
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
                f"UPDATE customers SET {fields} "
                f"WHERE customer_id = %s", values
            )
            conn.commit()
            return True
        except Exception:
            return False
        finally:
            cursor.close()
            conn.close()

    def delete(self):
        raise NotImplementedError(
            "You cannot delete customer"
        )          

if __name__ == "__main__":
    model = CustomerModel()

    my_customer = model.get_all()
    print(my_customer)


