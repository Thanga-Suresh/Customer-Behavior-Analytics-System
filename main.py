from src.data_cleaning_transformation import process_data
from src.db_loader import create_tables, load_dataframe_to_db, execute_query
from src.data_analysis import (get_sales_by_country, get_monthly_sales_trend, 
                                get_top_products, generate_descriptive_stats)
from src.data_visualization import (plot_sales_by_country, plot_monthly_sales_trend,
                                        plot_top_products, plot_correlation_heatmap)

def main():
    print("=" * 60)
    print("CUSTOMER BEHAVIOR ANALYTICS")
    print("=" * 60)
    
    # Step 1: Clean and transform data
    print("\n[1] Cleaning and transforming data...")
    cleaned_df = process_data()
    
    # Step 2: Create database and load data
    print("\n[2] Loading data into SQLite database...")
    create_tables()
    load_dataframe_to_db(cleaned_df)
    
    # Step 3: Run SQL analysis
    print("\n[3] Running SQL analysis...")
    sales_by_country = get_sales_by_country()
    monthly_sales = get_monthly_sales_trend()
    top_products = get_top_products()
    stats = generate_descriptive_stats()
    
    print("\nDescriptive Statistics:")
    print(stats)
    
    # Step 4: Create visualizations
    print("\n[4] Creating visualizations...")
    plot_sales_by_country(sales_by_country)
    plot_monthly_sales_trend(monthly_sales)
    plot_top_products(top_products)
    
    # Get full data for correlation
    full_data = execute_query("SELECT * FROM transactions")
    plot_correlation_heatmap(full_data)
    
    
    print("\nOutputs:")
    print("- Cleaned data: data/processed/cleaned_data.csv")
    print("- Database: database/customer_data.db")
    print("- Visualizations: reports/images/")

if __name__ == "__main__":
    main()
