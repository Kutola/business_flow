from models.report_model import ReportModel
from utils.log_config import get_logger
from datetime import date, timedelta
from config import Config

logger = get_logger(__name__)

class ReportService:
    def __init__(self, report_model=None):
        self.report_model = report_model or ReportModel()

    def get_daily_summary(self):
        # calls report_model, fills result, returns structured data
        logger.debug('daily_summary_requested')

        summary = self.report_model.daily_summary()

        if not summary or summary['total_transactions'] == 0:
            logger.info("daily_summary_empty", date=str(date.today()))
            return {
                'total_transactions': 0,
                'total_revenue': 0.00,
                'total_cost': 0.00,
                'gross_profit': 0.00
            }
        result = {
            'total_transactions': summary['total_transactions'],
            'total_revenue': float(summary['total_revenue']),
            'total_cost': float(summary['total_cost']),
            'gross_profit': float(summary['gross_profit'])
        }

        logger.info(
            "daily_summary_generated",
            transactions=result['total_transactions'],
            revenue=result['total_revenue'],
            profit=result['gross_profit']
        )
        return result

    def get_weekly_trend(self):
        # calls report_model, fills missing days, logs result
        logger.debug("weekly_summary_requested")

        raw_data = self.report_model.weekly_trend()
        complete_data = self._fill_missing_days(raw_data)

        logger.info(
            "weekly_trend_generated",
            days_with_sales=len(raw_data),
            days_total=len(complete_data)
        )
        return complete_data    

    def get_low_stock_alerts(self, threshold=None):
        # uses Config.LOW_STOCK_THRESHOLD as default
        # calls report_model, logs alerts, returns list
        if threshold is None:
            threshold = Config.LOW_STOCK_THRESHOLD

        logger.debug("low_stock_check", threshold=threshold)

        alerts = self.report_model.low_stock_alert(threshold)

        if alerts:
            logger.warning(
                "low_stock_detected",
                count=len(alerts),
                threshold=threshold,
                products=[a['name'] for a in alerts])
                    
        else:
            logger.info("stock_levels_healthy", threshold=threshold)

        return alerts      
        
    def _fill_missing_days(self, data, days=7):
        # Build lookup for fast date access
        results_by_date = {row['sale_date']: row for row in data}

        complete_data = []

        for i in range(days):
            current_day = date.today() - timedelta(days=days-1-i)

            if current_day in results_by_date:
                row = results_by_date[current_day]
                complete_data.append({
                    'sale_date': current_day,
                    'total_transactions': row['total_transactions'],
                    'revenue': float(row['revenue']),
                    'profit': float(row['profit'])
                })
            else:
                complete_data.append({
                    'sale_date': current_day,
                    'total_transactions': 0,
                    'revenue': 0.0,
                    'profit': 0.0
                })    
        return complete_data        