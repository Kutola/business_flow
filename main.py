
from utils.logger import setup_logging, get_logger

setup_logging()
logger = get_logger(__name__)

# Initialize once at application startup
setup_logging()
logger = get_logger(__name__)

from models.product_model import ProductModel
from services.sale_service import SaleService

# Test 1 - Valid sale
service = SaleService()
result = service.process_sale(
    product_id=15,
    customer_id=8,
    user_id=16,
    quantity_sold=2,
    payment_mode="M-Pesa"
)
print(result)

# Test 2 - Invalid quantity type
result2 = service.process_sale(
    product_id=15,
    customer_id=8,
    user_id=16,
    quantity_sold='three',
    payment_mode="Cash"
)
print(result2)

# Test 3 - Oversell attemp
result3 = service.process_sale(
    product_id=11,
    customer_id=8,
    user_id=16,
    quantity_sold=500,
    payment_mode="Cash"
)
print(result3)