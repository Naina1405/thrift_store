import pandas as pd
import numpy as np
import os
import re

def clean_price_str(val):
    """Clean string price values from Dataset A into numeric float."""
    if pd.isna(val):
        return np.nan
    val_str = str(val).replace('POR:', '').replace('R$', '').replace(' ', '').strip()
    # Remove thousand dots and replace decimal comma with dot
    val_str = val_str.replace('.', '').replace(',', '.')
    try:
        res = float(val_str)
        return res if res >= 0 else np.nan
    except ValueError:
        return np.nan

def clean_price_numeric(val):
    """Clean float/int price values from Datasets B & C."""
    if pd.isna(val):
        return np.nan
    try:
        res = float(val)
        return res if res >= 0 else np.nan
    except (ValueError, TypeError):
        return np.nan

def standardize_brand(brand):
    """Standardize brand names and handle unbranded items."""
    if pd.isna(brand) or not str(brand).strip():
        return 'Unbranded / No Tag'
    
    b_str = str(brand).strip().lower()
    if b_str in ['sem marca', 'sem etiqueta', 'sem marca / sem etiqueta', 'no brand', 'unknown', 'nan', 'null', 'na']:
        return 'Unbranded / No Tag'
    
    # Capitalize title
    return str(brand).strip().title()

def standardize_condition(condition):
    """Standardize product condition categories."""
    if pd.isna(condition) or not str(condition).strip():
        return 'Unknown'
    
    c_str = str(condition).strip().lower()
    if 'gently' in c_str:
        return 'Gently Used'
    elif 'vintage' in c_str:
        return 'Vintage'
    elif 'with tag' in c_str:
        return 'New With Tag'
    elif 'without tag' in c_str:
        return 'New Without Tag'
    elif 'new' in c_str:
        return 'New'
    elif 'used' in c_str or 'usado' in c_str:
        return 'Used'
    else:
        return str(condition).strip().title()

def standardize_size(size):
    """Standardize apparel size categories."""
    if pd.isna(size) or not str(size).strip():
        return 'Unknown'
    
    s_str = str(size).strip().upper()
    if s_str in ['P', 'S', 'PEQUENO', 'SMALL']:
        return 'P (Small)'
    elif s_str in ['M', 'MEDIO', 'MÉDIO', 'MEDIUM']:
        return 'M (Medium)'
    elif s_str in ['G', 'L', 'GRANDE', 'LARGE']:
        return 'G (Large)'
    elif s_str in ['GG', 'XL', 'EXTRA GRANDE', 'EXTRA LARGE']:
        return 'GG (Extra Large)'
    elif s_str in ['U', 'UNICO', 'ÚNICO', 'ONE SIZE']:
        return 'One Size'
    elif s_str.isdigit():
        return f"Size {s_str}"
    else:
        return s_str

def extract_category(row):
    """Extract standard product category based on product title, keywords, and description."""
    text_corpus = ""
    for col in ['Product_Name', 'Keyword_1', 'Keyword_2', 'Keyword_3', 'Description_PT']:
        if col in row and pd.notna(row[col]):
            text_corpus += " " + str(row[col]).lower()
    
    if not text_corpus.strip():
        return 'Other Apparel'
    
    if re.search(r'\b(vestido|saia|dress|skirt)\b', text_corpus):
        return 'Dresses & Skirts'
    elif re.search(r'\b(camisa|camiseta|blusa|top|shirt|t-shirt|regata|cropped|body|t-shirt)\b', text_corpus):
        return 'Tops & Shirts'
    elif re.search(r'\b(jaqueta|casaco|blazer|cardigan|moletom|colete|jacket|coat|parka|trench)\b', text_corpus):
        return 'Jackets & Outerwear'
    elif re.search(r'\b(calça|calca|jeans|pants|trousers|pantalon|legging)\b', text_corpus):
        return 'Pants & Jeans'
    elif re.search(r'\b(short|shorts|bermuda)\b', text_corpus):
        return 'Shorts'
    elif re.search(r'\b(sapato|sandália|sandalia|sapatilha|bota|tênis|tenis|scarpin|salto|rasteira|sandal|shoes|boot|sneaker)\b', text_corpus):
        return 'Footwear'
    elif re.search(r'\b(bolsa|bag|óculos|oculos|glasses|cinto|belt|carteira|reloj|relógio|relogio|bijouteria|colar|brinco|anel|mochila)\b', text_corpus):
        return 'Bags & Accessories'
    elif re.search(r'\b(biquíni|biquini|maiô|maio|lingerie|sutiã|sutia|swimwear)\b', text_corpus):
        return 'Swimwear & Lingerie'
    else:
        return 'Other Apparel'

def process_datasets(raw_dir='data/raw', processed_dir='data/processed', reports_dir='reports'):
    """Main processing function to clean raw CSVs and build master dataset."""
    os.makedirs(processed_dir, exist_ok=True)
    os.makedirs(reports_dir, exist_ok=True)
    
    print("Loading raw CSV files...")
    path_a = os.path.join(raw_dir, 'Thrift_Store_A_English.csv')
    path_b = os.path.join(raw_dir, 'Thrift_Store_B_English.csv')
    path_c = os.path.join(raw_dir, 'Thrift_Store_C_English.csv')
    
    df_a = pd.read_csv(path_a, sep=';', encoding='utf-8-sig', low_memory=False)
    df_b = pd.read_csv(path_b, sep=';', encoding='utf-8-sig', low_memory=False)
    df_c = pd.read_csv(path_c, sep=';', encoding='utf-8-sig', low_memory=False)
    
    # Generate Data Quality Audit Report
    audit_data = []
    for name, df in [('Thrift_Store_A', df_a), ('Thrift_Store_B', df_b), ('Thrift_Store_C', df_c)]:
        audit_data.append({
            'Dataset': name,
            'Total_Rows': len(df),
            'Total_Columns': len(df.columns),
            'Exact_Duplicates': df.duplicated().sum(),
            'Verified_Rows': (df['Verification_Status'] == 'Verified').sum() if 'Verification_Status' in df.columns else 0,
            'Page_Unavailable_Rows': (df['Verification_Status'] == 'Page unavailable').sum() if 'Verification_Status' in df.columns else 0,
            'Missing_Brand_Count': df['Brand'].isnull().sum() if 'Brand' in df.columns else 0,
            'Missing_Price_Count': df['Discounted_Price'].isnull().sum() if 'Discounted_Price' in df.columns else 0,
        })
    df_audit = pd.DataFrame(audit_data)
    df_audit.to_csv(os.path.join(reports_dir, 'data_quality_report.csv'), index=False)
    print(f"Data quality audit report saved to {os.path.join(reports_dir, 'data_quality_report.csv')}")
    
    # Filter Verified rows
    df_a_v = df_a[df_a['Verification_Status'] == 'Verified'].copy()
    df_b_v = df_b[df_b['Verification_Status'] == 'Verified'].copy()
    df_c_v = df_c[df_c['Verification_Status'] == 'Verified'].copy()
    
    # Clean Prices
    df_a_v['Discounted_Price'] = df_a_v['Discounted_Price'].apply(clean_price_str)
    df_a_v['Original_Price'] = df_a_v['Original_Price'].apply(clean_price_str)
    
    df_b_v['Discounted_Price'] = df_b_v['Discounted_Price'].apply(clean_price_numeric)
    df_b_v['Original_Price'] = df_b_v['Original_Price'].apply(clean_price_numeric)
    
    df_c_v['Discounted_Price'] = df_c_v['Discounted_Price'].apply(clean_price_numeric)
    df_c_v['Original_Price'] = df_c_v['Original_Price'].apply(clean_price_numeric)
    
    # Record Inventory Transition Status (Scrape A -> Scrape B)
    merged_trans = pd.merge(
        df_a_v[['Product_ID', 'Availability', 'Discounted_Price', 'Date']].rename(
            columns={'Availability': 'Status_Nov13_15', 'Discounted_Price': 'Price_Nov13_15', 'Date': 'Date_Nov13_15'}),
        df_b_v[['Product_ID', 'Availability', 'Discounted_Price', 'Date']].rename(
            columns={'Availability': 'Status_Nov18_21', 'Discounted_Price': 'Price_Nov18_21', 'Date': 'Date_Nov18_21'}),
        on='Product_ID', how='inner'
    )
    
    def classify_transition(row):
        s1, s2 = row['Status_Nov13_15'], row['Status_Nov18_21']
        if s1 == 'Available' and s2 == 'Sold':
            return 'Converted (Available -> Sold)'
        elif s1 == 'Available' and s2 == 'Available':
            return 'Stagnant (Available -> Available)'
        elif s1 == 'Sold' and s2 == 'Sold':
            return 'Remained Sold'
        elif s1 == 'Sold' and s2 == 'Available':
            return 'Relisted (Sold -> Available)'
        else:
            return 'Other'
            
    merged_trans['Transition_Type'] = merged_trans.apply(classify_transition, axis=1)
    trans_path = os.path.join(processed_dir, 'product_status_transitions.csv')
    merged_trans.to_csv(trans_path, index=False)
    print(f"Product status transitions dataset saved to {trans_path} ({len(merged_trans)} records)")
    
    # Merge Verified Records into Single Unified Master Product Catalog
    # Priority for rich details: Dataset B > Dataset C > Dataset A
    df_b_v['Snapshot_Source'] = 'Scrape B (Nov 18-21)'
    df_c_v['Snapshot_Source'] = 'Scrape C (Nov 17)'
    df_a_v['Snapshot_Source'] = 'Scrape A (Nov 13-15)'
    
    # Combine datasets
    master_df = pd.concat([df_b_v, df_c_v, df_a_v], ignore_index=True)
    # Deduplicate by Product_ID keeping the first occurrence (which prioritizes B > C > A)
    master_df = master_df.drop_duplicates(subset=['Product_ID'], keep='first').copy()
    
    print(f"Consolidated Master Catalog contains {len(master_df)} unique verified product listings.")
    
    # Standardize Attributes
    print("Standardizing brands, conditions, sizes, and extracting categories...")
    master_df['Brand'] = master_df['Brand'].apply(standardize_brand)
    master_df['Condition'] = master_df['Condition'].apply(standardize_condition)
    master_df['Size'] = master_df['Size'].apply(standardize_size)
    master_df['Colors'] = master_df['Colors'].fillna('Not Specified').astype(str).str.title()
    master_df['Category'] = master_df.apply(extract_category, axis=1)
    
    return master_df

if __name__ == '__main__':
    df_master = process_datasets()
    print("Data cleaning completed successfully.")
