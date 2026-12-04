-- ====================================================================
-- 02_product_analysis.sql
-- Online Thrift Store: Product & Brand Analytics Queries
-- ====================================================================

-- 1. Top 20 Revenue Generating Brands
SELECT 
    Brand,
    COUNT(Product_ID) AS Total_Listings,
    SUM(CASE WHEN Availability = 'Sold' THEN 1 ELSE 0 END) AS Units_Sold,
    ROUND(SUM(CASE WHEN Availability = 'Sold' THEN Discounted_Price ELSE 0 END), 2) AS Total_Revenue,
    ROUND(AVG(CASE WHEN Availability = 'Sold' THEN Discounted_Price ELSE NULL END), 2) AS Brand_ASP,
    ROUND(CAST(SUM(CASE WHEN Availability = 'Sold' THEN 1 ELSE 0 END) AS FLOAT) / COUNT(Product_ID) * 100.0, 2) AS Brand_STR_Pct
FROM thrift_store_cleaned
GROUP BY Brand
HAVING COUNT(Product_ID) >= 10
ORDER BY Total_Revenue DESC
LIMIT 20;

-- 2. Performance by Product Condition
SELECT 
    Condition,
    COUNT(Product_ID) AS Total_Listings,
    SUM(CASE WHEN Availability = 'Sold' THEN 1 ELSE 0 END) AS Units_Sold,
    ROUND(SUM(CASE WHEN Availability = 'Sold' THEN Discounted_Price ELSE 0 END), 2) AS Condition_Revenue,
    ROUND(AVG(CASE WHEN Availability = 'Sold' THEN Discounted_Price ELSE NULL END), 2) AS Condition_ASP,
    ROUND(CAST(SUM(CASE WHEN Availability = 'Sold' THEN 1 ELSE 0 END) AS FLOAT) / COUNT(Product_ID) * 100.0, 2) AS Condition_STR_Pct
FROM thrift_store_cleaned
GROUP BY Condition
ORDER BY Total_Listings DESC;

-- 3. Top Sizes by Demand & Volume
SELECT 
    Size,
    COUNT(Product_ID) AS Total_Listings,
    SUM(CASE WHEN Availability = 'Sold' THEN 1 ELSE 0 END) AS Units_Sold,
    ROUND(SUM(CASE WHEN Availability = 'Sold' THEN Discounted_Price ELSE 0 END), 2) AS Size_Revenue,
    ROUND(CAST(SUM(CASE WHEN Availability = 'Sold' THEN 1 ELSE 0 END) AS FLOAT) / COUNT(Product_ID) * 100.0, 2) AS Size_STR_Pct
FROM thrift_store_cleaned
GROUP BY Size
HAVING COUNT(Product_ID) >= 50
ORDER BY Units_Sold DESC
LIMIT 15;
