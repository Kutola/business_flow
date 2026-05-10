# FastAPI entry point

from fastapi import FastAPI
from utils.log_config import setup_logging, get_logger
from api.routes import products, sales, customers, reports
import traceback
from fastapi import Request
from fastapi.responses import JSONResponse, FileResponse
from fastapi.staticfiles import StaticFiles


# Initialize logging
setup_logging()
logger = get_logger(__name__)

# Create FastAPI application
app = FastAPI(
    title="Business Flow API",
    description="Inventory and sales management for Kenyan MSMEs",
    version="2.0.0"
)

@app.get("/app", tags=['UI'])
def serve_ui():
    return FileResponse("index.html")

# Register routes
app.include_router(products.router, prefix="/products", tags=["Products"])
app.include_router(sales.router, prefix="/sales", tags=["Sales"])
app.include_router(customers.router, prefix="/customers", tags=["Customers"])
app.include_router(reports.router, prefix="/reports", tags=["Reports"])

@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    error_detail = traceback.format_exc()
    logger.error("unhandled_exception", error=str(exc), traceback=error_detail)
    return JSONResponse(
        status_code=500,
        content={"detail": str(exc), "traceback": error_detail}
    )

@app.get("/", tags=["Health"])
def root():
    logger.info("health_check", status="ok")
    return {
        "system": "Business Flow API",
        "version": "2.0.0",
        "status": "running",
        "docs": "/docs"
    }
