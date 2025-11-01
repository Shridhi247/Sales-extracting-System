"""
Main Application File
Yeh file complete application ko run karti hai
"""

import sys
import os

# Path set karo
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.database_handler import DatabaseHandler
from src.report_generator import ReportGenerator


def main():
    """
    Main function - Application ka entry point
    """
    print("\n" + "="*80)
    print("SALES REPORTING SYSTEM")
    print("="*80 + "\n")
    
    # Step 1: Database handler initialize karo
    print("Step 1: Initializing Database...")
    db_handler = DatabaseHandler()
    
    # Step 2: Tables create karo
    print("\nStep 2: Creating Tables...")
    db_handler.create_tables()
    
    # Step 3: Sample data insert karo
    print("\nStep 3: Inserting Sample Data...")
    db_handler.insert_sample_products()
    db_handler.insert_sample_sales()
    
    # Step 4: Report generator initialize karo
    print("\nStep 4: Generating Reports...")
    report_gen = ReportGenerator(db_handler)
    
    # Step 5: Reports generate karo
    report_gen.generate_sales_summary()
    report_gen.generate_category_wise_report()
    report_gen.generate_top_customers_report()
    
    # Step 6: Database connection close karo
    print("\n" + "="*80)
    print("Application completed successfully!")
    print("="*80 + "\n")
    db_handler.close()


if __name__ == "__main__":
    """
    Yeh ensure karta hai ki script directly run ho rahi hai
    (imported nahi ho rahi)
    """
    try:
        main()
    except Exception as e:
        print(f"\n✗ Application error: {e}")
        sys.exit(1)
