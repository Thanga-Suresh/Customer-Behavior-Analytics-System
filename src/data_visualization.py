import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

def plot_sales_by_country(df, output_path='reports/images/sales_by_country.png'):
    """Create bar chart for sales by country"""
    plt.figure(figsize=(12, 6))
    top_countries = df.head(10)
    plt.bar(top_countries['Country'], top_countries['TotalSales'])
    plt.xlabel('Country')
    plt.ylabel('Total Sales')
    plt.title('Top 10 Countries by Sales')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.savefig(output_path)
    plt.show()
    plt.close()
    print(f"Saved: {output_path}")

def plot_monthly_sales_trend(df, output_path='reports/images/monthly_sales_trend.png'):
    """Create line chart for monthly sales trend"""
    plt.figure(figsize=(12, 6))
    plt.plot(df['Month'], df['MonthlySales'], marker='o')
    plt.xlabel('Month')
    plt.ylabel('Sales')
    plt.title('Monthly Sales Trend')
    plt.xticks(rotation=45, ha='right')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(output_path)
    plt.show()
    plt.close()
    print(f"Saved: {output_path}")

def plot_top_products(df, output_path='reports/images/top_products.png'):
    """Create bar chart for top products"""
    plt.figure(figsize=(12, 6))
    plt.barh(df['Description'], df['Revenue'])
    plt.xlabel('Revenue')
    plt.ylabel('Product')
    plt.title('Top 10 Products by Revenue')
    plt.tight_layout()
    plt.savefig(output_path)
    plt.show()
    plt.close()
    print(f"Saved: {output_path}")

def plot_correlation_heatmap(df, output_path='reports/images/correlation_heatmap.png'):
    """Create correlation heatmap"""
    plt.figure(figsize=(10, 8))
    numeric_cols = df.select_dtypes(include=['number']).columns
    corr_matrix = df[numeric_cols].corr()
    sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', center=0, fmt='.2f')
    plt.title('Correlation Heatmap')
    plt.tight_layout()
    plt.savefig(output_path)
    plt.show()
    plt.close()
    print(f"Saved: {output_path}")
