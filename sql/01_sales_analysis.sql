-- ====================================================================
-- 01_sales_analysis.sql
-- Online Thrift Store: Sales Analytics & Revenue Queries
-- ====================================================================

-- 1. Overall Sales Executive Summary
SELECT 
    COUNT(Product_ID) AS Total_Listings,
    SUM(CASE WHEN Availability = 'Sold' THEN 1 ELSE 0 END) AS Units_Sold,
    SUM(CASE WHEN Availability = 'Available' THEN 1 ELSE 0 END) AS Available_Inventory,
    ROUND(CAST(SUM(CASE WHEN Availability = 'Sold' THEN 1 ELSE 0 END) AS FLOAT) / COUNT(Product_ID) * 100.0, 2) AS Sell_Through_Rate_Pct,
    ROUND(SUM(CASE WHEN Availability = 'Sold' THEN Discounted_Price ELSE 0 END), 2) AS Total_Observed_Revenue,
    ROUND(AVG(CASE WHEN Availability = 'Sold' THEN Discounted_Price ELSE NULL END), 2) AS Average_Selling_Price_ASP,
    ROUND(AVG(Discount_Percentage), 2) AS Average_Discount_Depth_Pct
FROM thrift_store_cleaned;

-- 2. Revenue & Units Sold by Product Category
SELECT 
    Category,
    COUNT(Product_ID) AS Total_Listings,
    SUM(CASE WHEN Availability = 'Sold' THEN 1 ELSE 0 END) AS Units_Sold,
    ROUND(SUM(CASE WHEN Availability = 'Sold' THEN Discounted_Price ELSE 0 END), 2) AS Category_Revenue,
    ROUND(AVG(CASE WHEN Availability = 'Sold' THEN Discounted_Price ELSE NULL END), 2) AS Category_ASP,
    ROUND(CAST(SUM(CASE WHEN Availability = 'Sold' THEN 1 ELSE 0 END) AS FLOAT) / COUNT(Product_ID) * 100.0, 2) AS Category_STR_Pct
FROM thrift_store_cleaned
GROUP BY Category
ORDER BY Category_Revenue DESC;

-- 3. Monthly Sales Trends (where scrape date parsed)
SELECT 
    Year,
    Month,
    Month_Name,
    COUNT(Product_ID) AS Total_Listings,
    SUM(CASE WHEN Availability = 'Sold' THEN 1 ELSE 0 END) AS Units_Sold,
    ROUND(SUM(CASE WHEN Availability = 'Sold' THEN Discounted_Price ELSE 0 END), 2) AS Monthly_Revenue
FROM thrift_store_cleaned
WHERE Year IS NOT NULL
GROUP BY Year, Month, Month_Name
ORDER BY Year, Month;
