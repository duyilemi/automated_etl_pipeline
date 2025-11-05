# src/extract.py
import pandas as pd
import glob
import os
from .logger import logger
from .config import INPUT_DIR, SUPPORTED_EXTENSIONS


class DataExtractor:
    def __init__(self):
        self.input_dir = INPUT_DIR

    def find_data_files(self):
        """Find all supported data files in input directory"""
        logger.log("Searching for data files...")

        all_files = []
        for extension in SUPPORTED_EXTENSIONS:
            pattern = os.path.join(self.input_dir, f"*{extension}")
            files = glob.glob(pattern)
            all_files.extend(files)

        logger.log(f"Found {len(all_files)} data file(s)")
        return sorted(all_files)  # Sort for consistent order

    def read_csv_file(self, file_path):
        """Read a single CSV file"""
        try:
            df = pd.read_csv(file_path)
            logger.log(
                f"Successfully read CSV: {os.path.basename(file_path)} - {len(df)} rows"
            )
            return df
        except Exception as e:
            logger.log(f"Error reading CSV {file_path}: {str(e)}", "ERROR")
            return None

    def read_excel_file(self, file_path):
        """Read a single Excel file"""
        try:
            df = pd.read_excel(file_path, sheet_name=0)  # First sheet
            logger.log(
                f"Successfully read Excel: {os.path.basename(file_path)} - {len(df)} rows"
            )
            return df
        except Exception as e:
            logger.log(f"Error reading Excel {file_path}: {str(e)}", "ERROR")
            return None

    def extract_all_data(self):
        """Extract and combine all data files"""
        files = self.find_data_files()

        if not files:
            logger.log("No data files found in input directory", "WARNING")
            return pd.DataFrame()

        all_dataframes = []

        for file_path in files:
            file_ext = os.path.splitext(file_path)[1].lower()

            if file_ext == ".csv":
                df = self.read_csv_file(file_path)
            elif file_ext == ".xlsx":
                df = self.read_excel_file(file_path)
            else:
                logger.log(f"Unsupported file type: {file_path}", "WARNING")
                continue

            if df is not None and not df.empty:
                all_dataframes.append(df)

        if all_dataframes:
            combined_data = pd.concat(all_dataframes, ignore_index=True)
            total_rows = sum(len(df) for df in all_dataframes)
            logger.log(
                f"Extraction complete: Combined {len(all_dataframes)} files into {len(combined_data)} rows"
            )
            return combined_data
        else:
            logger.log("No valid data found in any files", "WARNING")
            return pd.DataFrame()


# Convenience function
def extract_data():
    extractor = DataExtractor()
    return extractor.extract_all_data()
