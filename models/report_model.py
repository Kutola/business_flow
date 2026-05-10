from database.connection import get_connection
from models.base_model import BaseModel

class ReportModel(BaseModel):

    # Daily sales report
    def daily_summary(self):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            query = """
                SELECT
                    COUNT(sales.sale_id) as total_transactions,
                    SUM(sales.quantity_sold * products.selling_price) as total_revenue,
                    SUM(sales.quantity_sold * products.buying_price) as total_cost,
                    SUM((products.selling_price - products.buying_price) 
                        * sales.quantity_sold) as gross_profit
                FROM sales
                JOIN products ON sales.product_id = products.product_id
                WHERE DATE(sales.date) = CURDATE()    
            """
            cursor.execute(query)
            day_report = cursor.fetchone()
            return day_report
        except Exception as e:
            print(f"ERROR! {e}")
            return None
        finally:
            cursor.close()
            conn.close()

    def weekly_trend(self):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            query = """
                SELECT 
                    DATE(sales.date) as sale_date,
                    COUNT(sales.sale_id) as total_transactions,
                    SUM(sales.quantity_sold * products.selling_price) as revenue,
                    SUM((products.selling_price - products.buying_price) 
                        * sales.quantity_sold) as profit
                FROM sales
                JOIN products ON sales.product_id = products.product_id
                WHERE DATE(sales.date) BETWEEN DATE_SUB(CURDATE(), INTERVAL 7 DAY) 
                AND CURDATE()
                GROUP BY DATE(sales.date)
                ORDER BY DATE(sales.date) ASC   
            """        
            cursor.execute(query)
            return cursor.fetchall()
        except Exception as e:
            return []
        finally:
            cursor.close()
            conn.close()   

    def best_selling_today(self):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            query = """
                SELECT
                    products.name,
                    products.unit,
                    SUM(sales.quantity_sold) as total_sold,
                    SUM((products.selling_price - products.buying_price)
                        * sales.quantity_sold) as product_profit
                FROM sales        
                JOIN products ON sales.product_id = products.product_id
                WHERE DATE(sales.date) = CURDATE()
                GROUP BY products.product_id, products.name, products.unit
                ORDER BY total_sold DESC
                LIMIT 1
            """  
            cursor.execute(query)
            return cursor.fetchone()
        except Exception as e:
            return None
        finally:
            cursor.close()
            conn.close()

    def best_selling_weekly(self):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            query = """
                SELECT
                    products.name,
                    products.unit,
                    SUM(sales.quantity_sold) as total_sold,
                    SUM((products.selling_price - products.buying_price)
                        * sales.quantity_sold) as product_profit
                FROM sales
                JOIN products ON sales.product_id = products.product_id
                WHERE DATE(sales.date) BETWEEN DATE_SUB(CURDATE(), INTERVAL 7 DAY) AND CURDATE()
                GROUP BY products.product_id, products.name, products.unit
                ORDER BY total_sold DESC
                LIMIT 1        
            """        
            cursor.execute(query)
            best_selling = cursor.fetchone()
            return best_selling
        except Exception as e:
            return None
        finally:
            cursor.close()
            conn.close()

    def low_stock_alert(self, threshold: int):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            query = """
                SELECT name, category, quantity_in_stock, unit
                FROM products
                WHERE quantity_in_stock <= %s
                ORDER BY quantity_in_stock ASC
            """
            cursor.execute(query, (threshold,))
            alerts = cursor.fetchall()
            return alerts
        except Exception as e:
            return []
        finally:
            cursor.close()
            conn.close()

    # BaseModel contract
    def add(self):
        raise NotImplementedError("ReportModel is read-only")
    
    def update(self, id: int, **kwargs):
        raise NotImplementedError("ReportModel is read-only")
    
    def get_by_id(self, id: int):
        raise NotImplementedError("ReportModel uses aggregate queries, not row lookups.")
    
    def get_all(self):
        raise NotImplementedError("ReportModel uses specific report method, not get_all")
    
    def delete(self, id: int):
        raise NotImplementedError("ReportModel is read-only")  