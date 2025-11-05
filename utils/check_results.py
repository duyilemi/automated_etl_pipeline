# check_results.py
import pandas as pd


def check_results():
    print("Checking ETL Pipeline Results")
    print("=" * 50)

    try:
        # Read the cleaned data
        df = pd.read_csv("output_data/cleaned_sales_data.csv")

        print(f"Total records: {len(df):,}")
        print(f"Columns: {list(df.columns)}")
        print()

        # Check data quality
        if "sales_amount" in df.columns:
            print(f"Total sales: ${df['sales_amount'].sum():,.2f}")
            print(f"Missing sales amounts: {df['sales_amount'].isnull().sum()}")

        if "City" in df.columns:
            print(f"Unique cities: {df['City'].nunique()}")
            print(f"City value counts:")
            print(df["City"].value_counts())
            print()

        if "customer_id" in df.columns:
            print(f"Unique customers: {df['customer_id'].nunique()}")
            duplicates = df.duplicated().sum()
            print(f"Duplicate rows: {duplicates}")

        print("\n✅ ETL Pipeline completed successfully!")

    except FileNotFoundError:
        print("❌ No output file found. Run the ETL pipeline first.")


if __name__ == "__main__":
    check_results()
