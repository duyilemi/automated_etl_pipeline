# utils/create_sample_data.py
import pandas as pd
import os
import sys

# Add the parent directory to the path so we can import from src
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))

from src.logger import logger


def create_sample_files():
    """Create sample CSV files with intentional inconsistencies for ETL testing"""

    # Create input_data directory if it doesn't exist
    input_dir = "input_data"
    os.makedirs(input_dir, exist_ok=True)

    logger.log("Creating sample data files with intentional inconsistencies...")

    # =========================================================================
    # FILE 1: Week1_Sales.csv - First format with specific issues
    # =========================================================================

    week1_data = {
        "Customer ID": [
            "CUST001",
            "CUST002",
            "CUST003",
            "CUST004",
            "CUST005",
            "CUST001",
            "CUST006",
            "CUST007",
            "CUST008",
        ],
        "Transaction Date": [
            "01/15/23",
            "01/16/23",
            "01/17/23",
            "01/18/23",
            "01/19/23",
            "01/15/23",
            "01/20/23",
            "02/30/23",
            "01/21/23",
        ],  # Invalid date: 02/30/23
        "Sale_Amt": [
            250.50,
            150.00,
            None,
            75.25,
            420.75,
            250.50,
            89.99,
            199.99,
            320.00,
        ],  # Missing value
        "City": [
            "new york",
            "los angeles",
            "chicago",
            "NEW YORK",
            "Chicago",
            "new york",
            "",
            "boston",
            "san francisco",
        ],  # Inconsistent casing, missing value
        "Product Category": [
            "Electronics",
            "Clothing",
            "Home Goods",
            "Electronics",
            "Electronics",
            "Electronics",
            "Clothing",
            "Home Goods",
            "Electronics",
        ],
    }

    df1 = pd.DataFrame(week1_data)
    week1_file = os.path.join(input_dir, "Week1_Sales.csv")
    df1.to_csv(week1_file, index=False)
    logger.log(f"Created {week1_file} with {len(df1)} rows")
    logger.log(
        "  - Issues: Different column names, MM/DD/YY dates, inconsistent city names, missing values, duplicates"
    )

    # =========================================================================
    # FILE 2: Week2_Sales.csv - Different format with different issues
    # =========================================================================

    week2_data = {
        "Cust_ID": [
            "CUST009",
            "CUST010",
            "CUST011",
            "CUST012",
            "CUST013",
            "CUST009",
            "CUST014",
            "CUST015",
            "CUST016",
        ],
        "Date": [
            "2023-01-22",
            "2023-01-23",
            "2023-01-24",
            "2023-01-25",
            "2023-01-26",
            "2023-01-22",
            "2023-01-27",
            "2023-01-28",
            "2023-01-29",
        ],  # YYYY-MM-DD format
        "SalesAmount": [
            175.50,
            225.00,
            95.75,
            550.25,
            None,
            175.50,
            125.99,
            299.49,
            88.88,
        ],  # Missing value
        "City": [
            "new york",
            "LOS ANGELES",
            "chicago",
            "New York",
            "Chicago",
            "new york",
            "miami",
            "SAN FRANCISCO",
            "seattle",
        ],  # Inconsistent casing
        "Product Category": [
            "Electronics",
            "Clothing",
            "Home Goods",
            "Electronics",
            "Electronics",
            "Electronics",
            "Clothing",
            "Electronics",
            "Home Goods",
        ],
        "Region": [
            "North",
            "West",
            "Midwest",
            "North",
            "Midwest",
            "North",
            "South",
            "West",
            "West",
        ],  # Extra column
    }

    df2 = pd.DataFrame(week2_data)
    week2_file = os.path.join(input_dir, "Week2_Sales.csv")
    df2.to_csv(week2_file, index=False)
    logger.log(f"Created {week2_file} with {len(df2)} rows")
    logger.log(
        "  - Issues: Different column names, YYYY-MM-DD dates, inconsistent city names, extra 'Region' column, duplicates"
    )

    # =========================================================================
    # FILE 3: Week3_Report.csv - Additional file with more variations
    # =========================================================================

    week3_data = {
        "Customer ID": [
            "CUST017",
            "CUST018",
            "CUST019",
            "CUST020",
            "CUST021",
            "CUST022",
            "CUST023",
            "CUST024",
        ],
        "Sale_Amt": [
            445.00,
            67.50,
            234.75,
            189.99,
            None,
            156.25,
            278.90,
            99.99,
        ],  # Missing value
        "Transaction Date": [
            "01/30/23",
            "01/31/23",
            "02/01/23",
            "02/02/23",
            "02/03/23",
            "02/04/23",
            "13/45/23",
            "02/06/23",
        ],  # Invalid date: 13/45/23
        "City": [
            "denver",
            "Denver",
            "Phoenix",
            "phoenix",
            "DENVER",
            "las vegas",
            "Las Vegas",
            "salt lake city",
        ],  # Inconsistent casing
        "Product Category": [
            "Electronics",
            "Clothing",
            "Home Goods",
            "Electronics",
            "Clothing",
            "Home Goods",
            "Electronics",
            "Clothing",
        ],
        "Discount": [
            "10%",
            "5%",
            "15%",
            "0%",
            "20%",
            "10%",
            "5%",
            "25%",
        ],  # Different data type (string with %)
    }

    df3 = pd.DataFrame(week3_data)
    week3_file = os.path.join(input_dir, "Week3_Report.csv")
    df3.to_csv(week3_file, index=False)
    logger.log(f"Created {week3_file} with {len(df3)} rows")
    logger.log(
        "  - Issues: Different column order, invalid dates, string percentages, inconsistent city names"
    )

    # =========================================================================
    # FILE 4: Monthly_Summary.xlsx - Excel file with different structure
    # =========================================================================

    monthly_data = {
        "Cust_ID": ["CUST025", "CUST026", "CUST027", "CUST028"],
        "Date": ["2023-02-07", "2023-02-08", "2023-02-09", "2023-02-10"],
        "SalesAmount": [320.75, 145.50, 278.25, 89.99],
        "City": ["Austin", "austin", "PORTLAND", "portland"],  # Inconsistent casing
        "product_category": [
            "Electronics",
            "Clothing",
            "Home Goods",
            "Clothing",
        ],  # lowercase column
        "Region": ["South", "South", "West", "West"],
        "Status": ["Completed", "Pending", "Completed", "Refunded"],  # Extra column
    }

    df4 = pd.DataFrame(monthly_data)
    excel_file = os.path.join(input_dir, "Monthly_Summary.xlsx")
    df4.to_excel(excel_file, index=False, sheet_name="February_Sales")
    logger.log(f"Created {excel_file} with {len(df4)} rows")
    logger.log(
        "  - Issues: Excel format, lowercase column, inconsistent city names, extra columns"
    )

    # =========================================================================
    # Summary Report
    # =========================================================================

    total_rows = len(df1) + len(df2) + len(df3) + len(df4)

    logger.log("")
    logger.log("=" * 60)
    logger.log("SAMPLE DATA CREATION COMPLETE!")
    logger.log("=" * 60)
    logger.log(f"Total files created: 4")
    logger.log(f"Total test records: {total_rows}")
    logger.log("")
    logger.log("INTENTIONAL DATA QUALITY ISSUES INCLUDED:")
    logger.log("✅ Column name inconsistencies (Customer ID vs Cust_ID)")
    logger.log("✅ Date format variations (MM/DD/YY vs YYYY-MM-DD)")
    logger.log("✅ Text data inconsistencies (mixed case cities)")
    logger.log("✅ Missing values (empty sales amounts and cities)")
    logger.log("✅ Duplicate records (exact duplicate rows)")
    logger.log("✅ Invalid dates (02/30/23, 13/45/23)")
    logger.log("✅ Different file formats (CSV and Excel)")
    logger.log("✅ Extra columns in some files (Region, Discount, Status)")
    logger.log("✅ Different column order across files")
    logger.log("✅ Mixed data types (string percentages)")
    logger.log("")
    logger.log("These issues will be cleaned by the ETL pipeline:")
    logger.log("  - Standardized column names")
    logger.log("  - Consistent date formats")
    logger.log("  - Proper text capitalization")
    logger.log("  - Missing value handling")
    logger.log("  - Duplicate removal")
    logger.log("  - Invalid data flagging")
    logger.log("")
    logger.log("Ready to test the ETL pipeline! Run: python run_pipeline.py")
    logger.log("=" * 60)

    return True


def display_sample_data_preview():
    """Display a preview of the created sample data"""
    print("\n" + "=" * 70)
    print("SAMPLE DATA PREVIEW")
    print("=" * 70)

    files = [
        ("Week1_Sales.csv", "First format with MM/DD/YY dates"),
        ("Week2_Sales.csv", "Second format with YYYY-MM-DD dates and Region column"),
        ("Week3_Report.csv", "Different column order and Discount column"),
        ("Monthly_Summary.xlsx", "Excel format with lowercase columns"),
    ]

    for filename, description in files:
        filepath = os.path.join("input_data", filename)
        if os.path.exists(filepath):
            if filename.endswith(".csv"):
                df = pd.read_csv(filepath)
                print(f"\n📊 {filename} - {description}")
                print(f"   Shape: {df.shape[0]} rows, {df.shape[1]} columns")
                print(f"   Columns: {list(df.columns)}")
                print(f"   First 2 rows:")
                print(df.head(2).to_string(index=False))
                print("   " + "-" * 50)
            elif filename.endswith(".xlsx"):
                df = pd.read_excel(filepath)
                print(f"\n📊 {filename} - {description}")
                print(f"   Shape: {df.shape[0]} rows, {df.shape[1]} columns")
                print(f"   Columns: {list(df.columns)}")
                print(f"   First 2 rows:")
                print(df.head(2).to_string(index=False))
                print("   " + "-" * 50)


def main():
    """Main function to create sample data"""
    print("🚀 ETL Pipeline Sample Data Generator")
    print("=" * 50)
    print("This script creates sample data files with intentional")
    print("inconsistencies to test the ETL pipeline.")
    print("")

    try:
        # Create sample files
        success = create_sample_files()

        if success:
            # Display preview
            display_sample_data_preview()

            print("\n🎉 Sample data created successfully!")
            print("")
            print("📁 Files created in 'input_data/' folder:")
            print("   • Week1_Sales.csv")
            print("   • Week2_Sales.csv")
            print("   • Week3_Report.csv")
            print("   • Monthly_Summary.xlsx")
            print("")
            print("🔧 Now test the ETL pipeline:")
            print("   1. Run: python run_pipeline.py")
            print("   2. Choose option 1 (Run once)")
            print("   3. Check 'output_data/' for cleaned results")
            print("")
            print("📊 Check 'logs/etl_log.txt' for detailed process information")
        else:
            print("❌ Failed to create sample data")

    except Exception as e:
        print(f"❌ Error creating sample data: {str(e)}")
        logger.log(f"Error in create_sample_data: {str(e)}", "ERROR")


if __name__ == "__main__":
    main()
