from database import get_connection
import mysql.connector
import bcrypt

class UserModel:
    def add_user(self, name, role, password, phone):
        conn = get_connection()
        cursor = conn.cursor()
        try:
            hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
            query = """
                INSERT INTO users (name, role, password, phone)
                VALUES (%s, %s, %s, %s)
            """
            values = (name, role, hashed, phone)
            cursor.execute(query, values)
            conn.commit()
            print(f"{name} added successfully.")
        except mysql.connector.IntegrityError:
            print(f"The phone number is already among the users")
        except Exception as e:
            print(f"Unexpected error: {e}")
        finally:
            cursor.close()
            conn.close()

    def verify_user(self, name, password):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM users WHERE name = %s", (name,))
            user = cursor.fetchone()
            if user and bcrypt.checkpw(password.encode('utf-8'), user['password'].encode('utf-8')):
                print(f"\nLogin successfull. Welcome {name}.")
                for key, value in user.items():
                    print(f"{key}----{value}")
            else:
                print("Invalid credentials. Try again.")
                return None
        finally: 
            cursor.close()
            conn.close()     

    def check_all_users(self):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM users")
        users = cursor.fetchall()
        for user in users:
            print("\nUser Details:")
            for key, value in user.items():
                print(f"{key}----{value}") 
        
        cursor.close()
        conn.close()     

    def update_status(self, user_id, status):
        conn = get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("UPDATE users SET status = %s WHERE user_id = %s", (status, user_id))     
            conn.commit()
            return {"Success": True, "message": f"User {user_id} status updated to {status}"}
        except Exception as e:
            conn.rollback()
            return{"Failed to update status": str(e)}
        finally:
            cursor.close()
            conn.close()
            

if __name__ == "__main__":
    model = UserModel()

    user = model.verify_user('Mike', '12345')
    print(user)         
