from utils.logger import setup_logging, get_logger
from services.report_service import ReportService

setup_logging()
logger = get_logger(__name__)

if __name__ == "__main__":
    logger.info("system_startup", status="starting")
    report = ReportService()

    # Daily summary
    print("\n" + "="*50)
    print("    BUSINESS FLOW - DAILY SUMMARY")
    print("="*50)
    summary = report.get_daily_summary()
    print(f"Transactions : {summary['total_transactions']}")
    print(f"Revenue      : KSh {summary['total_revenue']:.2f}")
    print(f"Cost         : KSh {summary['total_cost']:.2f}")
    print(f"Gross Profit : KSh {summary['gross_profit']:.2f}")

    # Weekly trend
    print("\n" + "="*50)
    print("    WEEKLY TREND")
    print("="*50)
    trend = report.get_weekly_trend()
    for day in trend:
        bar = "📊" * int(day['revenue'] / 50)
        status = "REST" if day['revenue'] == 0 else ""
        print(
            f"{day['sale_date']} | "
            f"KSh {day['revenue']:>8.2f} | "
            f"{day['total_transactions']} sales | "
            f"{bar} {status}"
        )

 #    Low stock alerts
    print("\n" + "="*50)
    print("    LOW STOCK ALERTS")
    print("="*50)
    alerts = report.get_low_stock_alerts()
    if alerts:
        for item in alerts:
            print(
                f"WARNING: {item['name']:20} | "
                f"{item['quantity_in_stock']} "
                f"{item['unit']} remaining"
            )    
    else:
        print("All stock levels healthy.")        


from models.sale_model import SaleModel

sales = SaleModel()

sales.add(
    product_id=16,
    customer_id=11,
    user_id=16,
    quantity_sold=9,
    payment_mode='Credit',
)