-- ====================================================================
-- 03_inventory_analysis.sql
-- Online Thrift Store: Inventory Velocity & Sell-Through Queries
-- ====================================================================

-- 1. Available vs Sold Inventory Summary
SELECT 
    Availability,
    COUNT(Product_ID) AS Item_Count,
    ROUND(CAST(COUNT(Product_ID) AS FLOAT) / (SELECT COUNT(*) FROM thrift_store_cleaned) * 100.0, 2) AS Catalog_Share_Pct,
    ROUND(SUM(Discounted_Price), 2) AS Total_Monetary_Value
FROM thrift_store_cleaned
GROUP BY Availability;

-- 2. Slow-Moving Inventory Identification (Available items with high price / low STR categories)
SELECT 
    Category,
    Brand,
    COUNT(Product_ID) AS Unsold_Listings_Count,
    ROUND(AVG(Discounted_Price), 2) AS Avg_Unsold_Price,
    ROUND(SUM(Discounted_Price), 2) AS Capital_Tied_Up
FROM thrift_store_cleaned
WHERE Availability = 'Available'
GROUP BY Category, Brand
HAVING COUNT(Product_ID) >= 20
ORDER BY Capital_Tied_Up DESC
LIMIT 20;

-- 3. Inventory Status Transitions (Fast-Moving Items from Nov 13-15 to Nov 18-21)
-- Requires loading product_status_transitions dataset into SQL
SELECT 
    Transition_Type,
    COUNT(Product_ID) AS Product_Count,
    ROUND(CAST(COUNT(Product_ID) AS FLOAT) / (SELECT COUNT(*) FROM product_status_transitions) * 100.0, 2) AS Transition_Pct
FROM product_status_transitions
GROUP BY Transition_Type
ORDER BY Product_Count DESC;
