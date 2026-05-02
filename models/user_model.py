from database.connection import get_connection
import mysql.connector
import bcrypt
from models.base_model import BaseModel

class UserModel(BaseModel):
    def add(self, **kwargs):
        name = kwargs.get('name')
        role = kwargs.get('role')
        password = kwargs.get('password')
        phone = kwargs.get('phone')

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
            return True
        except mysql.connector.IntegrityError:
            return False
        except Exception:
            return False
        finally:
            cursor.close()
            conn.close()

    def get_by_id(self, user_id):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM users WHERE user_id = %s", (user_id))
            return cursor.fetchone()
        except Exception:
            return None
        finally: 
            cursor.close()
            conn.close()     

    def get_all(self):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM users")
            return cursor.fetchall()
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
                f"UPDATE users SET {fields} "
                f"WHERE user_id = %s", values
            )
            conn.commit()
            return True
        except Exception as e:
            return False
        finally:
            cursor.close()
            conn.close()

    def delete(self, id: int):
        # Users cannot be deleted, they can become inactive
        raise NotImplementedError("Users cannot be deleted, "
        "their status can be activated to be inactive,"
        "because they are linked to sales")        
            

if __name__ == "__main__":
    model = UserModel()

    user = model.delete(16)
    print(user)         
