"""
Report Generator Module
SQL queries run karke reports generate karta hai
"""

import sys
import os

# Path set karo
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from src.database_handler import DatabaseHandler


class ReportGenerator:
    """
    Reports generate karne ke liye class
    """
    
    def __init__(self, db_handler):
        """
        Constructor
        Args:
            db_handler: DatabaseHandler ka instance
        """
        self.db = db_handler
    
    def generate_sales_summary(self):
        """
        Product-wise total sales calculate karta hai
        JOIN aur GROUP BY use karta hai
        """
        query = """
            SELECT 
                p.product_name,
                p.category,
                p.price,
                SUM(s.quantity) as total_quantity_sold,
                SUM(s.quantity * p.price) as total_revenue
            FROM sales s
            INNER JOIN products p ON s.product_id = p.product_id
            GROUP BY p.product_id, p.product_name, p.category, p.price
            ORDER BY total_revenue DESC
        """
        
        print("\n" + "="*80)
        print("SALES SUMMARY REPORT - PRODUCT WISE")
        print("="*80)
        
        results = self.db.execute_query(query)
        
        if results:
            print(f"{'Product Name':<20} {'Category':<15} {'Price':<10} {'Qty Sold':<10} {'Total Revenue':<15}")
            print("-"*80)
            
            total_revenue = 0
            for row in results:
                product_name, category, price, qty_sold, revenue = row
                print(f"{product_name:<20} {category:<15} ₹{price:<9.2f} {qty_sold:<10} ₹{revenue:<14.2f}")
                total_revenue += revenue
            
            print("-"*80)
            print(f"{'GRAND TOTAL':<56} ₹{total_revenue:<14.2f}")
            print("="*80)
        else:
            print("No sales data found!")
    
    def generate_category_wise_report(self):
        """Category-wise sales report"""
        query = """
            SELECT 
                p.category,
                COUNT(DISTINCT p.product_id) as product_count,
                SUM(s.quantity) as total_quantity_sold,
                SUM(s.quantity * p.price) as total_revenue
            FROM sales s
            INNER JOIN products p ON s.product_id = p.product_id
            GROUP BY p.category
            ORDER BY total_revenue DESC
        """
        
        print("\n" + "="*80)
        print("CATEGORY WISE SALES REPORT")
        print("="*80)
        
        results = self.db.execute_query(query)
        
        if results:
            print(f"{'Category':<20} {'Products':<12} {'Qty Sold':<12} {'Total Revenue':<15}")
            print("-"*80)
            
            for row in results:
                category, product_count, qty_sold, revenue = row
                print(f"{category:<20} {product_count:<12} {qty_sold:<12} ₹{revenue:<14.2f}")
            
            print("="*80)
        else:
            print("No data found!")
    
    def generate_top_customers_report(self):
        """Top customers ka report"""
        query = """
            SELECT 
                s.customer_name,
                COUNT(s.sale_id) as total_orders,
                SUM(s.quantity * p.price) as total_spent
            FROM sales s
            INNER JOIN products p ON s.product_id = p.product_id
            GROUP BY s.customer_name
            ORDER BY total_spent DESC
            LIMIT 5
        """
        
        print("\n" + "="*80)
        print("TOP 5 CUSTOMERS BY SPENDING")
        print("="*80)
        
        results = self.db.execute_query(query)
        
        if results:
            print(f"{'Customer Name':<25} {'Total Orders':<15} {'Total Spent':<15}")
            print("-"*80)
            
            for row in results:
                customer_name, total_orders, total_spent = row
                print(f"{customer_name:<25} {total_orders:<15} ₹{total_spent:<14.2f}")
            
            print("="*80)
        else:
            print("No customer data found!")
