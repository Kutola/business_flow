from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from services.sale_service import SaleService
from utils.log_config import get_logger

logger = get_logger(__name__)
router = APIRouter()
service = SaleService()

class SaleCreate(BaseModel):
    product_id: int
    customer_id: int
    user_id: int
    quantity_sold: float
    payment_mode: str

@router.get("/")
def get_all_sales():
    sales = service.get_all_sales()
    return {"sales": sales, "count": len(sales)}

@router.post("/")
def process_sale(sale: SaleCreate):
    result = service.process_sale(
        product_id=sale.product_id,
        customer_id=sale.customer_id,
        user_id=sale.user_id,
        quantity_sold=sale.quantity_sold,
        payment_mode=sale.payment_mode        
    )
    if not result["success"]:
        raise HTTPException(status_code=400, detail=result["message"])
    return result