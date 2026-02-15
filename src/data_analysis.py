import pandas as pd
from src.db_loader import execute_query

def get_sales_by_country():
    """Get total sales by country"""
    query = """
    SELECT Country, SUM(TotalAmount) as TotalSales, COUNT(*) as TransactionCount
    FROM transactions
    GROUP BY Country
    ORDER BY TotalSales DESC
    """
    return execute_query(query)

def get_monthly_sales_trend():
    """Get monthly sales trend"""
    query = """
    SELECT strftime('%Y-%m', InvoiceDate) as Month, SUM(TotalAmount) as MonthlySales
    FROM transactions
    GROUP BY Month
    ORDER BY Month
    """
    return execute_query(query)

def get_top_products():
    """Get top 10 products by revenue"""
    query = """
    SELECT Description, SUM(TotalAmount) as Revenue, SUM(Quantity) as TotalQuantity
    FROM transactions
    GROUP BY Description
    ORDER BY Revenue DESC
    LIMIT 10
    """
    return execute_query(query)

def get_customer_summary():
    """Get customer purchase summary"""
    query = """
    SELECT Customer_ID, COUNT(DISTINCT Invoice) as OrderCount, SUM(TotalAmount) as TotalSpent
    FROM transactions
    WHERE Customer_ID IS NOT NULL
    GROUP BY Customer_ID
    ORDER BY TotalSpent DESC
    LIMIT 20
    """
    return execute_query(query)

def generate_descriptive_stats():
    """Generate descriptive statistics from database"""
    query = "SELECT * FROM transactions"
    df = execute_query(query)
    stats = df[['Quantity', 'Price', 'TotalAmount']].describe()
    return stats
