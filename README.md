# E-commerce Return Rate Investigation

## 1. Problem Statement
Return rates for the e-commerce company increased from 8% to 17%+, causing major losses in logistics and operations. This project investigates the statistical factors driving product returns and provides data-driven recommendations to reduce them.

## 2. Dataset Description
A synthetic dataset of 5,000 e-commerce orders was generated, containing:
- order_id, customer_id, category, price, discount_percent
- promised_delivery_days, actual_delivery_days, delivery_delay_days
- customer_rating, returned (target variable)

## 3. Statistical Methods
- Descriptive statistics (mean, median, std, quartiles)
- Correlation analysis (heatmap)
- IQR-based outlier detection
- Independent samples t-test for hypothesis testing
- Customer segmentation based on behavioral rules

## 4. Return Findings
- Overall return rate: 23.5%
- Highest return categories: Clothing, Footwear, Electronics
- Delivery delay and discount percentage show positive correlation with returns
- Customer rating shows negative correlation with returns
- T-test confirms delivery delay significantly impacts returns (p = 0.0003)

## 5. Visual Insights
See the `images/` folder for:
- Return rate by category (bar chart)
- Price/Delay/Discount vs Return status (boxplots)
- Correlation heatmap
- Customer segment distribution

## 6. Recommendations
- Improve sizing guides for Clothing/Footwear
- Tighten delivery SLAs and communicate delays proactively
- Review heavy discount campaigns (30%+) for return risk
- Monitor high-return customer segment (153 customers, 3+ returns)

## 7. Future Scope
- Use real-world e-commerce datasets for validation
- Build a predictive model (logistic regression / classification) to flag high-return-risk orders before shipping
- Conduct chi-square tests on categorical variables (category vs returned)