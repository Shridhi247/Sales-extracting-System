# Sales Reporting System

A simple Python-based sales reporting system that demonstrates database operations, SQL queries, and object-oriented programming concepts.

##  Project Overview

This project creates a SQLite database to store product and sales information, then generates various analytical reports using SQL queries. It showcases fundamental concepts required for data engineering and business intelligence applications.

## Technologies Used

- **Language:** Python 3.7+
- **Database:** SQLite3
- **Concepts:** OOP, SQL Queries, Database Design, Data Aggregation

##  Project Structure

sales-reporting-system/
│
├── config/
│ └── database_config.py # Database configuration
│
├── src/
│ ├── database_handler.py # Database operations (OOP)
│ └── report_generator.py # Report generation logic
│
├── main.py # Main application entry point
├── requirements.txt # Project dependencies
└── README.md # Project documentation



## 🚀 Features

- **Database Management:** Create and manage SQLite database with proper schema
- **Data Insertion:** Insert sample products and sales data
- **SQL Queries:** Complex queries using JOIN, GROUP BY, and aggregations
- **Multiple Reports:**
  - Product-wise sales summary
  - Category-wise revenue analysis
  - Top customers by spending
- **OOP Design:** Clean, modular code using classes and methods
- **Error Handling:** Basic exception handling for database operations

## 💻 How to Run

### Prerequisites
- Python 3.7 or higher installed

### Steps

1. Clone the repository:git clone https://github.com/yourusername/sales-reporting-system.git
cd sales-reporting-system

text

2. Run the application:
python main.py

text

The script will:
- Create a SQLite database
- Create necessary tables
- Insert sample data
- Generate multiple reports

##  Sample Output

The application generates three types of reports:

1. **Sales Summary Report:** Shows product-wise sales with total revenue
2. **Category Report:** Aggregates sales by product category
3. **Top Customers:** Lists top 5 customers by total spending

##  Key SQL Concepts Demonstrated

- Table creation with PRIMARY KEY and FOREIGN KEY constraints
- INSERT operations with multiple records
- INNER JOIN between tables
- Aggregate functions (SUM, COUNT)
- GROUP BY clause for data aggregation
- ORDER BY for sorting results
- Complex SELECT queries with multiple columns

##  OOP Concepts Used

- **Classes:** `DatabaseHandler`, `ReportGenerator`, `DatabaseConfig`
- **Encapsulation:** Methods for specific operations
- **Constructor/Destructor:** `__init__` and `__del__` methods
- **Modular Design:** Separation of concerns across files

##  Future Enhancements

- [ ] Add data validation and input sanitization
- [ ] Implement error logging to file
- [ ] Add date range filters for reports
- [ ] Create visualization charts using matplotlib
- [ ] Add command-line arguments for custom queries
- [ ] Implement data export to CSV/Excel
- [ ] Add unit tests

##  Skills Demonstrated

- Python Programming
- SQL and Database Management
- Object-Oriented Programming (OOP)
- Data Aggregation and Analysis
- Code Organization and Structure
- Documentation

##  License

This project is open source and available for educational purposes

##  Author

Your Name - [Shridhi ](https://github.com/Shridhikashyap)

##  Acknowledgments

Created as a demonstration project for database and Python skills, relevant for data engineering and business intelligence roles.
