import pandas as pd
import os

DATA_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'raw', 'online_retail.xlsx')

def load_raw_data(filepath=DATA_PATH):
    """Load raw Excel file"""
    df = pd.read_excel(filepath)
    return df

def clean_data(df):
    """Clean missing values and duplicates"""
    df = df.dropna(subset=['Invoice', 'StockCode', 'Quantity', 'InvoiceDate', 'Price'])
    df = df.drop_duplicates()
    df = df[df['Quantity'] > 0]
    df = df[df['Price'] > 0]
    return df

def transform_data(df):
    """Convert data types and create new features"""
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
    df['TotalAmount'] = df['Quantity'] * df['Price']
    return df

def process_data(input_path=DATA_PATH, output_path='data/processed/cleaned_data.csv'):
    """Full cleaning and transformation pipeline"""
    df = load_raw_data(input_path)
    print(f"Loaded {len(df)} raw records")
    
    df = clean_data(df)
    print(f"After cleaning: {len(df)} records")
    
    df = transform_data(df)
    print("Data transformed successfully")
    
    df.to_csv(output_path, index=False)
    print(f"Saved cleaned data to {output_path}")
    
    return df
