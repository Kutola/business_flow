from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from models.customer_model import CustomerModel
from utils.log_config import get_logger

logger = get_logger(__name__)
router = APIRouter()
model = CustomerModel()

class CustomerCreate(BaseModel):
    name: str
    phone: str
    status: str

@router.get("/")
def get_all_customers():
    customers = model.get_all()
    return {"customers": customers, "count": len(customers)}

@router.get("/{customer_id}")
def get_customer(customer_id: int):
    customer = model.get_by_id(customer_id)
    if not customer:
        raise HTTPException(
            status_code=404,
            detail=f"Customer {customer_id} not found"
        )        
    return customer

@router.post("/")
def add_customer(customer: CustomerCreate):
    success = model.add(
        name=customer.name,
        phone=customer.phone,
        status=customer.status
    )    
    if not success:
        raise HTTPException(
            status_code=400,
            detail=f"Customer '{customer.name}' already exists."
        )
    return {
        "success": True,
        "message": f"Custmer '{customer.name}' added successfully"
    }