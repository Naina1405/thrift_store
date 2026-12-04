-- ====================================================================
-- 04_pricing_analysis.sql
-- Online Thrift Store: Pricing & Discount Analytics Queries
-- ====================================================================

-- 1. Performance Across Price Tiers
SELECT 
    Price_Range,
    COUNT(Product_ID) AS Total_Listings,
    SUM(CASE WHEN Availability = 'Sold' THEN 1 ELSE 0 END) AS Units_Sold,
    SUM(CASE WHEN Availability = 'Available' THEN 1 ELSE 0 END) AS Unsold_Units,
    ROUND(SUM(CASE WHEN Availability = 'Sold' THEN Discounted_Price ELSE 0 END), 2) AS Tier_Revenue,
    ROUND(CAST(SUM(CASE WHEN Availability = 'Sold' THEN 1 ELSE 0 END) AS FLOAT) / COUNT(Product_ID) * 100.0, 2) AS Sell_Through_Rate_Pct
FROM thrift_store_cleaned
GROUP BY Price_Range
ORDER BY Total_Listings DESC;

-- 2. Discount Depth vs Sell-Through Rate
SELECT 
    Discount_Range,
    COUNT(Product_ID) AS Total_Listings,
    SUM(CASE WHEN Availability = 'Sold' THEN 1 ELSE 0 END) AS Units_Sold,
    ROUND(AVG(Discount_Percentage), 2) AS Avg_Discount_Pct,
    ROUND(CAST(SUM(CASE WHEN Availability = 'Sold' THEN 1 ELSE 0 END) AS FLOAT) / COUNT(Product_ID) * 100.0, 2) AS Sell_Through_Rate_Pct,
    ROUND(SUM(CASE WHEN Availability = 'Sold' THEN Discounted_Price ELSE 0 END), 2) AS Revenue_Generated
FROM thrift_store_cleaned
GROUP BY Discount_Range
ORDER BY Sell_Through_Rate_Pct DESC;

-- 3. Highest Discounted Available Products (Candidate for Promotion / Clearance)
SELECT 
    Product_ID,
    Brand,
    Product_Name,
    Category,
    Original_Price_Filled AS Original_MSRP,
    Discounted_Price AS Thrift_Price,
    Discount_Percentage,
    Availability
FROM thrift_store_cleaned
WHERE Availability = 'Available' AND Discount_Percentage >= 70.0
ORDER BY Discount_Percentage DESC, Original_MSRP DESC
LIMIT 20;
