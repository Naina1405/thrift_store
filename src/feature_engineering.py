import pandas as pd
import numpy as np
import os

def engineer_features(df):
    """Derive financial metrics, price/discount bands, and date features."""
    df = df.copy()
    
    # Fill missing Original_Price with Discounted_Price if missing (0% discount assumption)
    df['Original_Price_Filled'] = np.where(
        df['Original_Price'].isna() | (df['Original_Price'] <= 0),
        df['Discounted_Price'],
        df['Original_Price']
    )
    
    # Calculate Discount Amount and Discount Percentage
    df['Discount_Amount'] = df['Original_Price_Filled'] - df['Discounted_Price']
    # Handle cases where Original_Price < Discounted_Price (negative discount set to 0)
    df['Discount_Amount'] = df['Discount_Amount'].apply(lambda x: max(0.0, x) if pd.notna(x) else 0.0)
    
    df['Discount_Percentage'] = np.where(
        df['Original_Price_Filled'] > 0,
        (df['Discount_Amount'] / df['Original_Price_Filled']) * 100.0,
        0.0
    )
    df['Discount_Percentage'] = df['Discount_Percentage'].clip(0.0, 100.0).round(2)
    
    # Binning Price Range (based on Discounted_Price in R$)
    price_bins = [-1, 50, 100, 200, 500, np.inf]
    price_labels = ['< R$ 50', 'R$ 50 - 100', 'R$ 100 - 200', 'R$ 200 - 500', '> R$ 500']
    df['Price_Range'] = pd.cut(df['Discounted_Price'], bins=price_bins, labels=price_labels)
    
    # Binning Discount Range
    discount_bins = [-1, 20, 40, 60, 80, 100.1]
    discount_labels = ['0 - 20%', '20 - 40%', '40 - 60%', '60 - 80%', '> 80%']
    df['Discount_Range'] = pd.cut(df['Discount_Percentage'], bins=discount_bins, labels=discount_labels)
    
    # Date Features
    df['Date_Parsed'] = pd.to_datetime(df['Date'], errors='coerce')
    df['Scrape_Date'] = df['Date_Parsed'].dt.date
    df['Year'] = df['Date_Parsed'].dt.year
    df['Month'] = df['Date_Parsed'].dt.month
    df['Month_Name'] = df['Date_Parsed'].dt.strftime('%B')
    df['Day_of_Week'] = df['Date_Parsed'].dt.strftime('%A')
    df['Hour'] = df['Date_Parsed'].dt.hour
    
    return df

def save_cleaned_dataset(df, output_path='data/processed/thrift_store_cleaned.csv'):
    """Save cleaned and feature-engineered dataset to CSV."""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"Cleaned dataset saved successfully to {output_path} ({len(df)} rows, {len(df.columns)} columns)")

if __name__ == '__main__':
    from data_cleaning import process_datasets
    df_master = process_datasets()
    df_engineered = engineer_features(df_master)
    save_cleaned_dataset(df_engineered)
