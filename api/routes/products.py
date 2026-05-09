from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from services.inventory_service import InventoryService
from utils.log_config import get_logger

logger = get_logger(__name__)
router = APIRouter()
service = InventoryService()

# Request body schema
class ProductCreate(BaseModel):
    name: str
    category: str
    buying_price: float
    selling_price: float
    quantity_in_stock: float
    unit: str

class ProductUpdate(BaseModel):
    selling_price: float = None
    buying_price: float = None
    quantity_in_stock: float = None
    category: str = None
    unit: str = None

@router.get("/")
def get_all_products():
    logger.debug("get_all_products_requested")
    products = service.get_all_products()
    return {"products": products, "count": len(products)}

@router.get("/{product_id}")
def get_product(product_id: int):
    product = service.get_product_by_id(product_id)
    if not product:
        raise HTTPException(
            status_code=404,
            detail=f"Product {product_id} not fount"
        )          
    return product

@router.post("/")
def add_product(product: ProductCreate):
    result = service.add_product(
        name=product.name,
        category=product.category,
        buying_price=product.buying_price,
        selling_price=product.selling_price,
        quantity_in_stock=product.quantity_in_stock,
        unit=product.unit 
    )
    if not result['success']:
        raise HTTPException(status_code=400, detail=result["message"])
    return result

@router.put("/{product_id}")
def update_product(product_id: int, product: ProductUpdate):
    updates = {k: v for k, v in product.dict().items() if v is not None}
    result = service.update_product(product_id, **updates)
    if not result["success"]:
        raise HTTPException(status_code=400, detail=result["message"])
    return result

@router.delete("/{product_id}")
def delete_product(product_id: int):
    result = service.delete_product(product_id)
    if not result ['success']:
        raise HTTPException(status_code=404, detail=result["message"])
    return result        