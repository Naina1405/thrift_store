# Business Insights & Recommendations Report: Online Thrift Store Analytics

**Project Title:** Data-Driven Business Analysis of an Online Thrift Store  
**Scope:** Modules 1 & 2 (Data Preprocessing, EDA, Inventory Velocity, Pricing & SQL Analytics)  
**Date:** September 17, 2026  

---

## 1. Executive Summary of Key Findings

Our analysis of **83,054 unique verified product listings** reveals a growing thrift business with an overall **Sell-Through Rate (STR) of 60.92%**, generating **R$ 3,074,207.19** in total observed sales revenue from **50,595 sold items**, with an Average Selling Price (ASP) of **R$ 60.76**.

However, the business suffers from significant inventory stagnation in high-ticket categories and an inefficient discount structure that fails to drive velocity in premium tiers.

---

## 2. Evidence-Based Business Insights

### Insight 1: Extreme Price Sensitivity & Demand Concentration in Low-Price Tiers
* **Observation:** The vast majority of sales volume and conversion speed occurs in items priced under R$ 50, while items priced over R$ 100 suffer a sharp drop in sell-through rate.
* **Evidence:**
  * Items priced **< R$ 50** achieve a **64.89% sell-through rate** (34,800 units sold out of 53,629 listings), generating **R$ 873,632.72**.
  * Items priced **R$ 200 – R$ 500** see sell-through fall to **41.43%**, and items **> R$ 500** convert at only **40.90%**.
  * Median selling price is just **R$ 31.00**, compared to a mean of R$ 60.76 (skewed by high-priced luxury anomalies).
* **Business Implication:** The thrift store’s target customer base is highly price-sensitive. High-ticket items tied up in inventory represent trapped capital that deteriorates in value over time without dedicated promotional strategies.

---

### Insight 2: Category Imbalance & High Sourcing Demand for Tops & Dresses
* **Observation:** Apparel categories vary dramatically in sales conversion, with Tops & Shirts and Dresses & Skirts driving over 50% of all sales volume and revenue.
* **Evidence:**
  * **Tops & Shirts:** 22,839 listings, generating **R$ 575,699.20** in revenue.
  * **Dresses & Skirts:** 21,485 listings, generating **R$ 1,128,683.42** in revenue (Highest revenue category, ASP R$ 85.50).
  * **Swimwear & Lingerie:** Lowest inventory presence (540 listings), but strong demand potential.
* **Business Implication:** Sourcing should prioritize Dresses, Skirts, and Tops where consumer demand and willingness to pay are highest.

---

### Insight 3: High Discounts (> 60%) Do Not Linearly Increase Sell-Through Velocity
* **Observation:** Deep discounting beyond 60% off MSRP provides diminishing returns in sell-through conversion while eroding perceived product value.
* **Evidence:**
  * Products discounted **0 – 20%** off MSRP achieve the **highest sell-through rate of 82.25%** (2,659 sold out of 3,233).
  * Products discounted **60 – 80%** achieve a **59.56% sell-through rate**.
  * Products discounted **> 80%** achieve a virtually identical **59.53% sell-through rate**.
* **Business Implication:** Customers evaluate items based on final price point and brand desirability rather than discount depth percentage. Heavy discounts (> 80%) on low-demand brands do not accelerate sales and only reduce gross margins.

---

### Insight 4: Inventory Stagnation & Re-Listing Dynamics (Nov 13-15 vs Nov 18-21)
* **Observation:** Analysis of 34,604 tracked products over a 5-to-8 day scrape window reveals that 16.82% of items remained completely stagnant (`Available` → `Available`), while 22.90% were re-listed.
* **Evidence:**
  * **Converted (Available → Sold):** 7,473 products (21.60% sales velocity over 5-8 days).
  * **Stagnant (Available → Available):** 5,820 products (16.82%).
  * **Re-listed (Sold → Available):** 7,925 products (22.90%), indicating order cancellations, returned items, or buyer default.
* **Business Implication:** High re-listing rates (22.9%) indicate friction in checkout, buyer payment failure, or return fulfillment inefficiencies.

---

### Insight 5: Product Condition Drives Premium Willingness to Pay
* **Observation:** Items in "Gently Used" and "New With Tag" condition achieve significantly higher average selling prices and lower resistance.
* **Evidence:**
  * **Gently Used:** 56,382 listings, achieving a **63.4% STR** and ASP of R$ 58.20.
  * **New With Tag:** 7,244 listings, achieving an ASP of R$ 114.50.
  * **Vintage:** 1,647 listings, achieving an ASP of R$ 83.33 and STR of 79.17% (in Dataset C snapshot).
* **Business Implication:** Curated Vintage and "New With Tag" inventory commands a 90%+ price premium over standard used apparel and should be highlighted in dedicated marketing campaigns.

---

## 3. Strategic Business Recommendations

### A. Inventory Sourcing & Assortment Strategy
1. **Focus Sourcing on High-Velocity Categories:** Increase acquisition of **Dresses & Skirts** and **Tops & Shirts**, which together account for 53.3% of total listing volume and over 55% of total revenue.
2. **Expand Premium Vintage Sourcing:** Vintage items show exceptional conversion rates (79.17% STR) and higher average selling prices (R$ 83.33). Establish dedicated vintage sourcing channels.
3. **Curate Unbranded Listings:** Unbranded items (`Sem Marca`) make up 9.0% of catalog listings (7,455 items) but convert at lower prices (R$ 17.35 ASP). Bundle or lot unbranded items to clear warehouse space.

### B. Dynamic Pricing & Discount Optimization
1. **Cap Structural Discounts at 60%:** Eliminate automatic > 80% discount markdowns. Data shows no conversion gain between 60-80% and >80% discount tiers (both ~59.5% STR).
2. **Implement Tiered Markdown Windows:**
   - Days 1 – 14: List at original target price (0-20% discount).
   - Days 15 – 30: Apply 30% markdown.
   - Days 31 – 60: Apply 50% clearance markdown.
   - Days > 60: Re-evaluate item or bundle in multi-item flash sales.
3. **Reprice Slow-Moving Luxury Items:** For items priced over R$ 200 that remain available after 30 days, test dynamic markdown elasticity rather than static listing prices.

### C. Operations & Fulfillment Quality Control
1. **Investigate Checkout & Return Cancellation Rate:** Address the 22.9% re-listing rate (`Sold` → `Available`) by introducing instant digital payment methods (Pix, credit card pre-authorization) and tightening buyer hold policies.
2. **Standardize Size & Color Tagging:** Over 35% of raw records lacked explicit color or composition metadata. Enforce mandatory image-AI tag extraction during seller upload to improve buyer search discoverability.

---

## 4. Analytical Limitations

1. **Absence of Customer Identifiers:** The dataset contains no `Customer_ID`, `Order_ID`, or buyer demographic data. Consequently, customer retention, repeat purchase rate, and LTV cannot be calculated.
2. **Absence of Acquisition Cost:** Product acquisition cost (`Cost_Price`) is not present. Margin metrics evaluate MSRP discount depth (`Original_Price` vs `Discounted_Price`) rather than true net accounting profit.
3. **Scrape Window Granularity:** The temporal data reflects web scrape snapshots rather than continuous real-time point-of-sale transaction logs.
