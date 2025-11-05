# src/config.py
import os

# File paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INPUT_DIR = os.path.join(BASE_DIR, "input_data")
OUTPUT_DIR = os.path.join(BASE_DIR, "output_data")
LOG_FILE = os.path.join(BASE_DIR, "logs", "etl_log.txt")

# Output file
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "cleaned_sales_data.csv")

# Supported file types
SUPPORTED_EXTENSIONS = [".csv", ".xlsx"]

# Data cleaning configurations
COLUMN_MAPPING = {
    "Customer ID": "customer_id",
    "Cust_ID": "customer_id",
    "Transaction Date": "transaction_date",
    "Date": "transaction_date",
    "Sale_Amt": "sales_amount",
    "SalesAmount": "sales_amount",
    "Product Category": "product_category",
}

# Default values for missing data
DEFAULT_VALUES = {"sales_amount": 0, "City": "Unknown"}
