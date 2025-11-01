
class DatabaseConfig:
    
    
    DB_NAME = 'sales_database.db'
    
    # Table creation queries
    CREATE_PRODUCTS_TABLE = """
        CREATE TABLE IF NOT EXISTS products (
            product_id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_name TEXT NOT NULL,
            category TEXT,
            price REAL NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """
    
    CREATE_SALES_TABLE = """
        CREATE TABLE IF NOT EXISTS sales (
            sale_id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER NOT NULL,
            quantity INTEGER NOT NULL,
            sale_date DATE NOT NULL,
            customer_name TEXT,
            FOREIGN KEY (product_id) REFERENCES products(product_id)
        )
    """
