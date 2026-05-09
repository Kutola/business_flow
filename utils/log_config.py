import structlog
import logging
import os
from datetime import datetime

def setup_logging():
    """
    Configure structlog for the entire application.
    Call once at application startup in main.py
    """

    # Create the log directory
    logs_dir = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        'logs'
    )
    os.makedirs(logs_dir, exist_ok=True)
    
    # Log file name by date - one file per day
    log_filename = os.path.join(
        logs_dir,
        f"business_flow_{datetime.now().strftime('%Y-%m-%d')}.log"
    )

    # Standard library logging - handles file output
    logging.basicConfig(
        format="%(message)s",
        handlers=[
            logging.FileHandler(log_filename),
            logging.StreamHandler()
        ],
        level=logging.DEBUG
    )

    # structlog configuration
    structlog.configure(
        processors=[
            structlog.stdlib.add_log_level,
            structlog.stdlib.add_logger_name,
            structlog.processors.TimeStamper(fmt="iso"),
            structlog.processors.StackInfoRenderer(),
            structlog.processors.format_exc_info,
            structlog.processors.JSONRenderer()
        ],
        wrapper_class=structlog.stdlib.BoundLogger,
        context_class=dict,
        logger_factory=structlog.stdlib.LoggerFactory(),
        cache_logger_on_first_use=True,
    )

def get_logger(name: str) -> logging.Logger:
    """
    Returns a configured logger for any module.
    Usage: logger = get_logger(__name__)
    """

    return structlog.get_logger(name)