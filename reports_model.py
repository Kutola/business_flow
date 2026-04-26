from database import get_connection

class ReportsModel:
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
            summary = cursor.fetchone()
            return summary
        except Exception as e:
            print(f"ERROR! {e}")
            return None
        finally:
            cursor.close()
            conn.close()

    def best_selling_product(self):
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
            product = cursor.fetchone()
            return product
        except Exception as e:
            print(f"Error finding best product: \n{e}") 
            return None
        finally:
            cursor.close()
            conn.close()

    def low_stock_alert(self, threshold=10):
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
            print(f"ERROR checking stock levels: {e}")
            return None
        finally:
            cursor.close()
            conn.close()



if __name__ == "__main__":
    reports = ReportsModel()

    print("=" * 50)
    print("       BUSINESS FLOW - DAILY SUMMARY")
    print("=" * 50)
    
    summary = reports.daily_summary()
    if summary:
        print(f"Total Transactions : {summary['total_transactions']}")
        print(f"Total Revenue      : KSh {summary['total_revenue']:.2f}")
        print(f"Total Cost         : KSh {summary['total_cost']:.2f}")
        print(f"Gross Profit       : KSh {summary['gross_profit']:.2f}")
    
    print("\n--- Best Selling Product Today ---")
    best = reports.best_selling_product()
    if best:
        print(f"Product  : {best['name']}")
        print(f"Sold     : {best['total_sold']} {best['unit']}")
        print(f"Profit   : KSh {best['product_profit']:.2f}")

    print("\n--- Low Stock Alerts ---")
    alerts = reports.low_stock_alert(threshold=10)
    if alerts:
        for product in alerts:
            print(f"WARNING: {product['name']} has only "
                  f"{product['quantity_in_stock']} {product['unit']} remaining")
    else:
        print("All stock levels are healthy.")