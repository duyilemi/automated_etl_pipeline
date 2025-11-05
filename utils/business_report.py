# business_report.py
import pandas as pd
from datetime import datetime


def generate_business_report():
    df = pd.read_csv("output_data/cleaned_sales_data.csv")

    print("BUSINESS INTELLIGENCE REPORT")
    print("Generated on:", datetime.now().strftime("%Y-%m-%d"))
    print("=" * 50)

    # Sales by Product Category
    if "product_category" in df.columns and "sales_amount" in df.columns:
        category_sales = df.groupby("product_category")["sales_amount"].sum()
        print("\nSALES BY PRODUCT CATEGORY:")
        for category, sales in category_sales.items():
            print(f"  {category}: ${sales:,.2f}")

    # Sales by City
    if "City" in df.columns and "sales_amount" in df.columns:
        city_sales = (
            df.groupby("City")["sales_amount"].sum().sort_values(ascending=False)
        )
        print("\nTOP SELLING CITIES:")
        for city, sales in city_sales.head(5).items():
            print(f"  {city}: ${sales:,.2f}")

    # Customer analysis
    if "customer_id" in df.columns and "sales_amount" in df.columns:
        customer_stats = df.groupby("customer_id")["sales_amount"].agg(["count", "sum"])
        print(f"\nCUSTOMER ANALYSIS:")
        print(f"  Total customers: {len(customer_stats)}")
        print(f"  Average orders per customer: {customer_stats['count'].mean():.1f}")
        print(f"  Average spend per customer: ${customer_stats['sum'].mean():.2f}")


if __name__ == "__main__":
    generate_business_report()
