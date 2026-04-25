from database import get_connection
import mysql.connector

class CustomerModel:
    def add_customer(self, name, phone, payment_mode):
        conn = get_connection()
        cursor = conn.cursor()
        try:
            query = """
                INSERT INTO customers(name, phone, payment_mode)
                VALUES (%s, %s, %s)
            """
            values = (name, phone, payment_mode)
            cursor.execute(query, values)
            conn.commit()
            print(f"Customer '{name} added successfully'")
        except mysql.connector.IntegrityError:
            print(f"Error: Customer '{name}' already exists.")
        except Exception as e:
            print(f"Unexpected error {e}")
        finally:
            cursor.close()
            conn.close()

    def get_all_customers(self):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM customers")
        customers = cursor.fetchall()
        cursor.close()
        conn.close()
        for customer in customers:
            print("\n\n📃 Customer Details:")
            for key, value in customer.items():
                print(f"{key}----{value}")

    def get_customer_by_id(self, customer_id):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        query = 'SELECT * FROM customers WHERE customer_id = %s'
        cursor.execute(query, (customer_id,))
        customer = cursor.fetchone()
        if customer is None:
            print("\nThe customer you are searching does not exist")
        else:    
            cursor.close()
            conn.close()
            return customer

if __name__ == "__main__":
    model = CustomerModel()

    my_customer = model.get_all_customers()
    print(my_customer)


