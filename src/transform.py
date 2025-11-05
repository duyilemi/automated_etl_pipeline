# src/transform.py
import pandas as pd
from .logger import logger
from .config import COLUMN_MAPPING, DEFAULT_VALUES


class DataTransformer:
    def __init__(self):
        self.original_row_count = 0

    def standardize_columns(self, df):
        """PROPERLY standardize column names by merging similar columns"""
        logger.log("Standardizing column names...")

        # Create a new DataFrame to store standardized data
        standardized_data = {}

        # For each target column, check all possible source columns
        for target_col, source_cols in self._get_reverse_mapping().items():
            if target_col in df.columns:
                # If target column already exists, use it
                standardized_data[target_col] = df[target_col]
            else:
                # Look for any of the source columns that might contain this data
                found_data = None
                for source_col in source_cols:
                    if source_col in df.columns:
                        if found_data is None:
                            # First time finding this data
                            found_data = df[source_col]
                        else:
                            # Combine with existing found data (fill missing values)
                            found_data = found_data.fillna(df[source_col])
                        logger.log(f"  - Mapping '{source_col}' → '{target_col}'")

                if found_data is not None:
                    standardized_data[target_col] = found_data
                else:
                    # Column not found in any form, create empty series
                    standardized_data[target_col] = pd.Series([None] * len(df))

        # Add any remaining columns that aren't in our mapping
        for col in df.columns:
            if (
                col not in standardized_data
                and col not in self._get_all_source_columns()
            ):
                standardized_data[col] = df[col]

        return pd.DataFrame(standardized_data)

    def _get_reverse_mapping(self):
        """Create reverse mapping: target_column -> list of possible source columns"""
        reverse_map = {}
        for source_col, target_col in COLUMN_MAPPING.items():
            if target_col not in reverse_map:
                reverse_map[target_col] = []
            reverse_map[target_col].append(source_col)
        return reverse_map

    def _get_all_source_columns(self):
        """Get all possible source column names"""
        return list(COLUMN_MAPPING.keys())

    def clean_text_data(self, df):
        """Clean and standardize text fields"""
        if "City" in df.columns:
            df["City"] = df["City"].astype(str).str.strip().str.title()
            logger.log("Cleaned City column")

        if "product_category" in df.columns:
            df["product_category"] = (
                df["product_category"].astype(str).str.strip().str.title()
            )
            logger.log("Cleaned product_category column")

        return df

    def handle_missing_values(self, df):
        """Handle missing values - simplified and safe"""
        logger.log("Handling missing values...")

        # Handle sales_amount
        if "sales_amount" in df.columns:
            missing_sales = df["sales_amount"].isna().sum()
            if missing_sales > 0:
                df["sales_amount"] = df["sales_amount"].fillna(0)
                logger.log(f"Filled {int(missing_sales)} missing sales amounts with 0")

        # Handle City
        if "City" in df.columns:
            missing_cities = df["City"].isna().sum()
            if missing_cities > 0:
                df["City"] = df["City"].fillna("Unknown")
                logger.log(
                    f"Filled {int(missing_cities)} missing cities with 'Unknown'"
                )

        return df

    def standardize_dates(self, df):
        """Standardize dates - simplified"""
        if "transaction_date" in df.columns:
            logger.log("Standardizing dates...")
            df["transaction_date"] = pd.to_datetime(
                df["transaction_date"], errors="coerce"
            )

            invalid_dates = df["transaction_date"].isna().sum()
            if invalid_dates > 0:
                logger.log(f"Found {int(invalid_dates)} invalid dates")

        return df

    def remove_duplicates(self, df):
        """Remove duplicates - simplified"""
        initial_count = len(df)
        df = df.drop_duplicates()
        final_count = len(df)

        removed = initial_count - final_count
        if removed > 0:
            logger.log(f"Removed {removed} duplicate rows")

        return df

    def transform_data(self, raw_data):
        """Main transformation method - with error handling"""
        if raw_data.empty:
            logger.log("No data to transform")
            return raw_data

        logger.log(f"Starting transformation of {len(raw_data)} rows")

        try:
            clean_data = raw_data.copy()

            # Apply transformations sequentially with error handling
            logger.log("Step 1: Standardizing column names...")
            clean_data = self.standardize_columns(clean_data)

            logger.log("Step 2: Cleaning text data...")
            clean_data = self.clean_text_data(clean_data)

            logger.log("Step 3: Handling missing values...")
            clean_data = self.handle_missing_values(clean_data)

            logger.log("Step 4: Standardizing dates...")
            clean_data = self.standardize_dates(clean_data)

            logger.log("Step 5: Removing duplicates...")
            clean_data = self.remove_duplicates(clean_data)

            logger.log(
                f"Transformation complete: {len(raw_data)} → {len(clean_data)} rows"
            )
            return clean_data

        except Exception as e:
            logger.log(f"Transformation error: {str(e)}", "ERROR")
            # Return original data if transformation fails
            return raw_data


def transform_data(raw_data):
    transformer = DataTransformer()
    return transformer.transform_data(raw_data)
