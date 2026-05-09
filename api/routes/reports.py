from fastapi import APIRouter, Query
from services.report_service import ReportService
from utils.log_config import get_logger

logger = get_logger(__name__)
router = APIRouter()
service = ReportService()

@router.get("/daily")
def daily_summary():
    return service.get_daily_summary()

@router.get("/weekly")
def weekly_trend():
    trend = service.get_weekly_trend()
    return {"trend": trend, "days": len(trend)}

@router.get("/low-stock")
def low_stock_alerts(threshold: int = Query(default=10, get=1)):
    alerts = service.get_low_stock_alerts(threshold=threshold)
    return {
        "alerts": alerts,
        "count": len(alerts),
        "threshold": threshold
    }