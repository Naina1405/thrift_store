import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set aesthetic styling
plt.style.use('seaborn-v0_8-whitegrid')
plt.rcParams['font.sans-serif'] = 'Arial, Helvetica, DejaVu Sans'
plt.rcParams['font.size'] = 10
plt.rcParams['axes.titlesize'] = 14
plt.rcParams['axes.labelsize'] = 12

def run_eda(processed_path='data/processed/thrift_store_cleaned.csv',
            trans_path='data/processed/product_status_transitions.csv',
            output_dir='reports/figures'):
    """Run exploratory data analysis, calculate KPIs, and save charts."""
    os.makedirs(output_dir, exist_ok=True)
    
    print("Loading cleaned datasets for EDA...")
    df = pd.read_csv(processed_path, low_memory=False)
    df_trans = pd.read_csv(trans_path, low_memory=False) if os.path.exists(trans_path) else None
    
    # Filter for sold items to analyze sales
    df_sold = df[df['Availability'] == 'Sold'].copy()
    
    # ----------------------------------------------------
    # KPI CALCULATIONS
    # ----------------------------------------------------
    total_listings = len(df)
    total_sold_units = len(df_sold)
    total_available_units = (df['Availability'] == 'Available').sum()
    overall_sell_through_rate = (total_sold_units / total_listings) * 100.0 if total_listings > 0 else 0
    
    total_observed_revenue = df_sold['Discounted_Price'].sum()
    total_potential_inventory_value = df['Discounted_Price'].sum()
    avg_selling_price = df_sold['Discounted_Price'].mean()
    median_selling_price = df_sold['Discounted_Price'].median()
    
    avg_discount_pct = df['Discount_Percentage'].mean()
    total_discount_given = df_sold['Discount_Amount'].sum()
    
    print("==================================================")
    print("EXECUTIVE KPI SUMMARY")
    print("==================================================")
    print(f"Total Unique Product Listings: {total_listings:,}")
    print(f"Total Units Sold: {total_sold_units:,}")
    print(f"Total Available Inventory: {total_available_units:,}")
    print(f"Overall Sell-Through Rate (STR): {overall_sell_through_rate:.2f}%")
    print(f"Total Observed Sales Revenue: R$ {total_observed_revenue:,.2f}")
    print(f"Total Potential Catalog Value: R$ {total_potential_inventory_value:,.2f}")
    print(f"Average Selling Price (ASP): R$ {avg_selling_price:.2f}")
    print(f"Median Selling Price: R$ {median_selling_price:.2f}")
    print(f"Average Discount Depth: {avg_discount_pct:.2f}%")
    print(f"Total Savings Provided to Buyers: R$ {total_discount_given:,.2f}")
    print("==================================================")
    
    # ----------------------------------------------------
    # CHART 1: REVENUE & UNITS SOLD BY CATEGORY
    # ----------------------------------------------------
    cat_summary = df.groupby('Category').agg(
        Total_Listings=('Product_ID', 'count'),
        Sold_Units=('Availability', lambda x: (x == 'Sold').sum()),
        Revenue=('Discounted_Price', lambda x: x[df.loc[x.index, 'Availability'] == 'Sold'].sum()),
        ASP=('Discounted_Price', lambda x: x[df.loc[x.index, 'Availability'] == 'Sold'].mean())
    ).reset_index()
    cat_summary['STR'] = (cat_summary['Sold_Units'] / cat_summary['Total_Listings']) * 100.0
    cat_summary = cat_summary.sort_values(by='Revenue', ascending=False)
    
    fig, ax1 = plt.subplots(figsize=(12, 6))
    sns.barplot(data=cat_summary, x='Category', y='Revenue', hue='Category', palette='Blues_r', legend=False, ax=ax1)
    ax1.set_title('Total Observed Revenue by Product Category (R$)', fontweight='bold', pad=15)
    ax1.set_ylabel('Revenue (R$)', fontweight='bold')
    ax1.set_xlabel('Product Category', fontweight='bold')
    plt.xticks(rotation=30, ha='right')
    
    for p in ax1.patches:
        height = p.get_height()
        if height > 0:
            ax1.annotate(f'R$ {height:,.0f}',
                         (p.get_x() + p.get_width() / 2., height),
                         ha='center', va='bottom', fontsize=9, xytext=(0, 3),
                         textcoords='offset points')
            
    plt.tight_layout()
    fig.savefig(os.path.join(output_dir, '01_sales_by_category.png'), dpi=300)
    plt.close()
    
    # ----------------------------------------------------
    # CHART 2: TOP 15 BRANDS BY REVENUE
    # ----------------------------------------------------
    brand_summary = df_sold.groupby('Brand').agg(
        Revenue=('Discounted_Price', 'sum'),
        Sold_Units=('Product_ID', 'count'),
        ASP=('Discounted_Price', 'mean')
    ).reset_index()
    top_15_brands = brand_summary.sort_values(by='Revenue', ascending=False).head(15)
    
    fig, ax = plt.subplots(figsize=(12, 6))
    sns.barplot(data=top_15_brands, y='Brand', x='Revenue', hue='Brand', palette='viridis', legend=False, ax=ax)
    ax.set_title('Top 15 Brands by Total Observed Revenue (R$)', fontweight='bold', pad=15)
    ax.set_xlabel('Revenue (R$)', fontweight='bold')
    ax.set_ylabel('Brand Name', fontweight='bold')
    
    for p in ax.patches:
        width = p.get_width()
        ax.annotate(f'R$ {width:,.0f}',
                     (width, p.get_y() + p.get_height() / 2.),
                     ha='left', va='center', fontsize=9, xytext=(5, 0),
                     textcoords='offset points')
                     
    plt.tight_layout()
    fig.savefig(os.path.join(output_dir, '02_top_15_brands.png'), dpi=300)
    plt.close()
    
    # ----------------------------------------------------
    # CHART 3: PRICE RANGE & SELL-THROUGH RATE
    # ----------------------------------------------------
    price_summary = df.groupby('Price_Range', observed=False).agg(
        Total_Listings=('Product_ID', 'count'),
        Sold_Units=('Availability', lambda x: (x == 'Sold').sum())
    ).reset_index()
    price_summary['STR'] = (price_summary['Sold_Units'] / price_summary['Total_Listings']) * 100.0
    
    fig, ax1 = plt.subplots(figsize=(10, 5))
    ax2 = ax1.twinx()
    
    sns.barplot(data=price_summary, x='Price_Range', y='Total_Listings', hue='Price_Range', palette='Blues', legend=False, ax=ax1, alpha=0.8)
    sns.lineplot(data=price_summary, x='Price_Range', y='STR', ax=ax2, color='#d9534f', marker='o', linewidth=2.5)
    
    ax1.set_title('Inventory Volume & Sell-Through Rate (STR %) Across Price Tiers', fontweight='bold', pad=15)
    ax1.set_xlabel('Price Tier (R$)', fontweight='bold')
    ax1.set_ylabel('Total Listings Count', fontweight='bold', color='#2b5b84')
    ax2.set_ylabel('Sell-Through Rate (%)', fontweight='bold', color='#d9534f')
    ax2.set_ylim(0, 100)
    
    plt.tight_layout()
    fig.savefig(os.path.join(output_dir, '03_price_distribution.png'), dpi=300)
    plt.close()
    
    # ----------------------------------------------------
    # CHART 4: DISCOUNT RANGE VS SELL-THROUGH RATE
    # ----------------------------------------------------
    disc_summary = df.groupby('Discount_Range', observed=False).agg(
        Total_Listings=('Product_ID', 'count'),
        Sold_Units=('Availability', lambda x: (x == 'Sold').sum())
    ).reset_index()
    disc_summary['STR'] = (disc_summary['Sold_Units'] / disc_summary['Total_Listings']) * 100.0
    
    fig, ax = plt.subplots(figsize=(10, 5))
    sns.barplot(data=disc_summary, x='Discount_Range', y='STR', hue='Discount_Range', palette='Greens', legend=False, ax=ax)
    ax.set_title('Observed Sell-Through Rate (%) by Discount Range', fontweight='bold', pad=15)
    ax.set_xlabel('Discount Range off MSRP (%)', fontweight='bold')
    ax.set_ylabel('Sell-Through Rate (%)', fontweight='bold')
    ax.set_ylim(0, 100)
    
    for p in ax.patches:
        height = p.get_height()
        ax.annotate(f'{height:.1f}%',
                     (p.get_x() + p.get_width() / 2., height),
                     ha='center', va='bottom', fontsize=10, xytext=(0, 3),
                     textcoords='offset points')
                     
    plt.tight_layout()
    fig.savefig(os.path.join(output_dir, '04_discount_vs_sellthrough.png'), dpi=300)
    plt.close()
    
    # ----------------------------------------------------
    # CHART 5: CONDITION PERFORMANCE
    # ----------------------------------------------------
    cond_summary = df.groupby('Condition').agg(
        Total_Listings=('Product_ID', 'count'),
        Sold_Units=('Availability', lambda x: (x == 'Sold').sum()),
        Revenue=('Discounted_Price', lambda x: x[df.loc[x.index, 'Availability'] == 'Sold'].sum()),
        ASP=('Discounted_Price', lambda x: x[df.loc[x.index, 'Availability'] == 'Sold'].mean())
    ).reset_index()
    cond_summary['STR'] = (cond_summary['Sold_Units'] / cond_summary['Total_Listings']) * 100.0
    cond_summary = cond_summary[cond_summary['Total_Listings'] >= 50].sort_values(by='Total_Listings', ascending=False)
    
    fig, ax = plt.subplots(figsize=(10, 5))
    sns.barplot(data=cond_summary, x='Condition', y='STR', hue='Condition', palette='Purples', legend=False, ax=ax)
    ax.set_title('Sell-Through Rate (%) by Product Condition', fontweight='bold', pad=15)
    ax.set_xlabel('Product Condition', fontweight='bold')
    ax.set_ylabel('Sell-Through Rate (%)', fontweight='bold')
    ax.set_ylim(0, 100)
    
    for p in ax.patches:
        height = p.get_height()
        ax.annotate(f'{height:.1f}%',
                     (p.get_x() + p.get_width() / 2., height),
                     ha='center', va='bottom', fontsize=10, xytext=(0, 3),
                     textcoords='offset points')
                     
    plt.tight_layout()
    fig.savefig(os.path.join(output_dir, '05_condition_performance.png'), dpi=300)
    plt.close()
    
    # ----------------------------------------------------
    # CHART 6: INVENTORY TRANSITION VELOCITY
    # ----------------------------------------------------
    if df_trans is not None:
        trans_counts = df_trans['Transition_Type'].value_counts().reset_index()
        trans_counts.columns = ['Transition_Type', 'Count']
        
        fig, ax = plt.subplots(figsize=(10, 5))
        sns.barplot(data=trans_counts, y='Transition_Type', x='Count', hue='Transition_Type', palette='rocket', legend=False, ax=ax)
        ax.set_title('Inventory Status Transition Velocity (Nov 13-15 to Nov 18-21)', fontweight='bold', pad=15)
        ax.set_xlabel('Number of Products', fontweight='bold')
        ax.set_ylabel('Transition Type', fontweight='bold')
        
        for p in ax.patches:
            width = p.get_width()
            ax.annotate(f'{width:,}',
                         (width, p.get_y() + p.get_height() / 2.),
                         ha='left', va='center', fontsize=10, xytext=(5, 0),
                         textcoords='offset points')
                         
        plt.tight_layout()
        fig.savefig(os.path.join(output_dir, '06_inventory_velocity.png'), dpi=300)
        plt.close()

    print(f"All EDA figures rendered successfully to {output_dir}/")

if __name__ == '__main__':
    run_eda()
