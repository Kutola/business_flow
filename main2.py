from models.sale_model import SaleModel

sales = SaleModel()

sales.add(
    product_id=17,
    customer_id=11,
    user_id=16,
    quantity_sold=13,
    payment_mode='M-Pesa',
)