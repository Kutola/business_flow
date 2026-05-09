from utils.log_config import get_logger
from models.sale_model import SaleModel
from models.product_model import ProductModel

logger = get_logger(__name__)

class SaleService:

    def __init__(self, sale_model=None, product_model=None):
        # Dependency injection - accepts external models for testing
        self.sale_model = sale_model or SaleModel()
        self.product_model = product_model or ProductModel()

    def process_sale(self, product_id, customer_id, user_id,
                     quantity_sold, payment_mode):
      
        logger.debug(
            "sale_attempt",
            product_id=product_id,
            quantity_sold=quantity_sold,
            payment_mode=payment_mode
        )

        # Layer 1 - Input validation
        try:
            quantity_sold = float(quantity_sold)
        except (TypeError, ValueError):
            return {
                "success": False,
                "message": "Quantity must be a number."
            }    
        
        if quantity_sold <= 0:
            return {
                "success": False,
                "message": "Invalid quantity, it must be greater than zero."
            }
        
        valid_modes = ["Cash", "M-Pesa", "Credit"]
        if payment_mode not in valid_modes:
            return {
                "success": False,
                "message": f"Payment mode must be one of: "
                           f"{', '.join(valid_modes)}"
            }   
        
        # Layer 2 - Business rules
        product = self.product_model.get_by_id(product_id)
        if not product:
            logger.warning(
                "sale_failed",
                reason="product_not_found",
                product_id=product_id
            )
            return {
                "success": False,
                "message": "Product does not exist."
            }
        
        if product["quantity_in_stock"] < quantity_sold:
            logger.warning(
                "sale_failed",
                reason="insufficient_stock",
                product_id=product_id,
                available=f"{float(product["quantity_in_stock"])} {product['unit']}",
                requested=quantity_sold
            )
            return {
                "success": False,
                "message": f"Insufficient stock.\n "
                           f"You have only {product['quantity_in_stock']} {product['unit']} of "
                           f"{product['name']} remaining."
            }
        
        # Layer 3 - Execute
        new_quantity = float(product["quantity_in_stock"]) - quantity_sold

        success = self.sale_model.add(
            product_id=product_id,
            customer_id=customer_id,
            user_id=user_id,
            quantity_sold=quantity_sold,
            payment_mode=payment_mode,
            new_quantity=new_quantity
        )

        if success:
            logger.info(
                "sale_processed",
                product=product['name'],
                quantity=quantity_sold,
                unit=product['unit'],
                user_id=user_id,
                customer_id=customer_id,
                payment_mode=payment_mode,
                remaining_stock=new_quantity
            )
            return {
                "success": True,
                "message": f"Sale recorded. {quantity_sold}"
                           f"{product['unit']} of {product['name']} sold",
                "remaining_stock": new_quantity           
            }
        
        logger.error(
            "sale_failed",
            reason="database_error",
            product_id=product_id
        )
        return {
            "success": False,
            "message": "Sale failed. Please try again."
        }
    
    def get_all_sales(self):
        sales = self.sale_model.get_all()
        logger.debug("Sales_retrieved", count=len(sales))
        return sales
        