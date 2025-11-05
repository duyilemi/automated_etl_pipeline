# src/load.py
import os
import pandas as pd
from .logger import logger
from .config import OUTPUT_FILE, OUTPUT_DIR


class DataLoader:
    def __init__(self):
        self.output_file = OUTPUT_FILE
        self._ensure_output_directory()

    def _ensure_output_directory(self):
        """Create output directory if it doesn't exist"""
        if not os.path.exists(OUTPUT_DIR):
            os.makedirs(OUTPUT_DIR)
            logger.log(f"Created output directory: {OUTPUT_DIR}")

    def generate_summary_stats(self, df):
        """Generate summary statistics for the loaded data"""
        stats = {}

        if not df.empty:
            stats["total_rows"] = len(df)
            stats["total_columns"] = len(df.columns)

            if "customer_id" in df.columns:
                stats["unique_customers"] = df["customer_id"].nunique()

            if "sales_amount" in df.columns:
                stats["total_sales"] = df["sales_amount"].sum()
                stats["average_sale"] = df["sales_amount"].mean()

            if "City" in df.columns:
                stats["unique_cities"] = df["City"].nunique()

        return stats

    def save_data(self, cleaned_data, output_path=None):
        """Save cleaned data to output file"""
        if output_path is None:
            output_path = self.output_file

        if cleaned_data.empty:
            logger.log("No data to save", "WARNING")
            return False

        try:
            # Save to CSV
            cleaned_data.to_csv(output_path, index=False)

            # Generate and log statistics
            stats = self.generate_summary_stats(cleaned_data)

            logger.log(f"Successfully saved data to: {output_path}")
            logger.log(
                f"Summary: {stats['total_rows']} rows, {stats['total_columns']} columns"
            )

            if "total_sales" in stats:
                logger.log(f"Total Sales: ${stats['total_sales']:,.2f}")
            if "unique_customers" in stats:
                logger.log(f"Unique Customers: {stats['unique_customers']}")

            return True

        except Exception as e:
            logger.log(f"Error saving data to {output_path}: {str(e)}", "ERROR")
            return False


# Convenience function
def load_data(cleaned_data, output_path=None):
    loader = DataLoader()
    return loader.save_data(cleaned_data, output_path)
