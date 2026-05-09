from models.sale_model import SaleModel
from models.customer_model import CustomerModel

customer = CustomerModel()

customers = customer.update(14,
                            name='Benbidii',
                            phone='0733322298',
                            status='Dormant')