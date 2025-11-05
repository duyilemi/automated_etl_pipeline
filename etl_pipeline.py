# etl_pipeline.py

# STEP 1: Import necessary libraries
import pandas as pd
import glob
import os
from datetime import datetime

# STEP 2: Define file paths - easy to change later
INPUT_FOLDER = "input_data"
OUTPUT_FILE = "output_data/cleaned_sales_data.csv"
LOG_FILE = "logs/etl_log.txt"

# STEP 3: Create output folders if they don't exist
os.makedirs("output_data", exist_ok=True)
os.makedirs("logs", exist_ok=True)