"""
Database Handler Module
Yeh class database connection aur operations ko handle karti hai
"""

import sqlite3
from datetime import datetime
import sys
import os

# Config import karne ke liye path set karo
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config.database_config import DatabaseConfig


class DatabaseHandler:
    """
    Database operations ko handle karne ke liye class
    Yeh class OOP concepts demonstrate karti hai
    """
    
    def __init__(self, db_name=None):
        """
        Constructor: Database connection initialize karta hai
        """
        self.db_name = db_name or DatabaseConfig.DB_NAME
        self.connection = None
        self.cursor = None
        self.connect()
    
    def connect(self):
        """Database se connection establish karta hai"""
        try:
            self.connection = sqlite3.connect(self.db_name)
            self.cursor = self.connection.cursor()
            print(f"✓ Database connection successful: {self.db_name}")
        except sqlite3.Error as e:
            print(f"✗ Database connection error: {e}")
            raise
    
    def create_tables(self):
        """Tables create karta hai agar exist nahi karti"""
        try:
            # Products table create karo
            self.cursor.execute(DatabaseConfig.CREATE_PRODUCTS_TABLE)
            print("✓ Products table created/verified")
            
            # Sales table create karo
            self.cursor.execute(DatabaseConfig.CREATE_SALES_TABLE)
            print("✓ Sales table created/verified")
            
            self.connection.commit()
        except sqlite3.Error as e:
            print(f"✗ Error creating tables: {e}")
            raise
    
    def insert_sample_products(self):
        """Sample products insert karta hai"""
        products = [
            ('Laptop', 'Electronics', 45000.00),
            ('Mobile Phone', 'Electronics', 15000.00),
            ('Desk Chair', 'Furniture', 5000.00),
            ('Notebook', 'Stationery', 50.00),
            ('Pen Set', 'Stationery', 150.00),
            ('Monitor', 'Electronics', 12000.00),
            ('Keyboard', 'Electronics', 1500.00),
            ('Mouse', 'Electronics', 500.00)
        ]
        
        try:
            self.cursor.executemany(
                'INSERT INTO products (product_name, category, price) VALUES (?, ?, ?)',
                products
            )
            self.connection.commit()
            print(f"✓ {len(products)} products inserted successfully")
        except sqlite3.Error as e:
            print(f"✗ Error inserting products: {e}")
            raise
    
    def insert_sample_sales(self):
        """Sample sales data insert karta hai"""
        sales = [
            (1, 2, '2024-10-15', 'Rahul Kumar'),
            (2, 1, '2024-10-16', 'Priya Sharma'),
            (3, 5, '2024-10-17', 'Amit Patel'),
            (1, 3, '2024-10-18', 'Sneha Singh'),
            (4, 10, '2024-10-19', 'Vikram Gupta'),
            (5, 8, '2024-10-20', 'Neha Reddy'),
            (6, 1, '2024-10-21', 'Rajesh Verma'),
            (2, 2, '2024-10-22', 'Anjali Mehta'),
            (7, 4, '2024-10-23', 'Sandeep Joshi'),
            (8, 15, '2024-10-24', 'Pooja Iyer')
        ]
        
        try:
            self.cursor.executemany(
                'INSERT INTO sales (product_id, quantity, sale_date, customer_name) VALUES (?, ?, ?, ?)',
                sales
            )
            self.connection.commit()
            print(f"✓ {len(sales)} sales records inserted successfully")
        except sqlite3.Error as e:
            print(f"✗ Error inserting sales: {e}")
            raise
    
    def execute_query(self, query, params=None):
        """
        Generic method to execute any SQL query
        """
        try:
            if params:
                self.cursor.execute(query, params)
            else:
                self.cursor.execute(query)
            return self.cursor.fetchall()
        except sqlite3.Error as e:
            print(f"✗ Query execution error: {e}")
            raise
    
    def close(self):
        """Database connection close karta hai"""
        if self.connection:
            self.connection.close()
            print("✓ Database connection closed")
    
    def __del__(self):
        """Destructor: Automatically connection close karta hai"""
        self.close()
