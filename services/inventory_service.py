from models.product_model import ProductModel
from utils.log_config import get_logger

logger = get_logger(__name__)

class InventoryService:
    def __init__(self, product_model=None):
        self.product_model = product_model or ProductModel()

    def get_all_products(self):
        products = self.product_model.get_all()
        return [
           {
               "product_id": p["product_id"],
               "name": p["name"],
               "category": p["category"],
               "buying_price": float(p["buying_price"]),
               "selling_price": float(p["selling_price"]),
               "quantity_in_stock": float(p["quantity_in_stock"]),
               "unit": p["unit"]
           }
           for p in products
       ]
    def get_product_by_id(self, product_id: int):
        product = self.product_model.get_by_id(product_id)
        if not product:
            return None
        return {
            "product_id": product["product_id"],
            "name": product["name"],
            "category": product["category"],
            "buying_price": float(product["buying_price"]),
            "selling_price": float(product["selling_price"]),
            "quantity_in_stock": float(product["quantity_in_stock"]),
            "unit": product["unit"]
        }   
    
    def add_product(self, **kwargs):
        # Check if selling price is higher than buying price
        if kwargs.get('selling_price') <= kwargs.get('buying_price'):
            return {
                "success": False,
                "message": "Selling price must be higher than buying price."
            }
        
        success = self.product_model.add(**kwargs)
        if success:
            logger.info("product_added", name=kwargs.get("name"))
            return {
                "success": True, 
                "message": f"product '{kwargs.get('name')}' added successfully"
                    }
        return {
            "success": False,
            "message": f"Product '{kwargs.get('name')}' already exists"
        }
    
    def update_product(self, product_id: int, **kwargs):
        product = self.product_model.get_by_id(product_id)
        if not product:
            return {
                "success": False,
                "message": "product not found"
            }
        success = self.product_model.update(product_id, **kwargs)
        if success:
            logger.info("product_updated", product_id=product_id)
            return {
                "success": True,
                "message": "Product updated successfully."
            }
        return {
            "success": False,
            "message": "Update failed."
        }
    
    def delete_product(self, product_id: int):
        product = self.product_model.get_by_id(product_id)
        if not product:
            return {
                "success": False,
                "message": "Product not found."
            }
        
        # Soft delete - never hard delete products with sales history
        success = self.product_model.update(product_id, status='inactive')
        if success:
            logger.info(
                "product_deactivated",
                product_id=product_id,
                name=product["name"]    
            )
            return {
                "success": True,
                "message": f"{product['name']} deactivated."
            }
        return {"success": False, "message": "Deactivation failed"}