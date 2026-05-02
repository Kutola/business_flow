import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # Database
    DB_HOST = os.getenv('DB_HOST', 'localhost')
    DB_USER = os.getenv('DB_USER', 'root')
    DB_PASSWORD = os.getenv('DB_PASSWORD')
    DB_NAME = os.getenv('DB_NAME', 'my_business')
    DB_POOL_SIZE = int(os.getenv('DB_POOL_SIZE', 5))
    POOL_NAME = os.getenv('POOL_NAME', 'business_flow_pool')

    # Business rules
    LOW_STOCK_THRESHOLD = int(os.getenv('LOW_STOCK_THRESHOLD', 10))