# E-commerce Revenue & Product Performance

**Role this showcases:** Data Analyst / Business Analyst / BI Developer

---

## Business Problem

An e-commerce brand operating for 2 years needs to understand where revenue is coming from and what's hurting growth. The Head of Revenue asked: *"Where is our money actually coming from, and what's killing our growth?*" This analysis answers that question using Python, statistical analysis, and clear visualizations — the exact output a real analyst would hand to a business stakeholder.

---

## Dataset

The synthetic dataset contains **2,500+ sales records** spanning January 2023 to December 2024 with the following characteristics:

| Attribute | Details |
|-----------|---------|
| **Rows** | 2,500+ orders |
| **Columns** | 13 fields (order_id, order_date, product details, pricing, location, customer, returns) |
| **Date Range** | Jan 2023 – Dec 2024 (24 months) |
| **Categories** | Electronics, Apparel, Home & Kitchen, Beauty, Sports |
| **Return Rate** | ~8% overall (12% for Apparel, 5% for Electronics) |

**What makes it realistic:**
- Q4 revenue spike (Diwali/festive season effect)
- February post-holiday dip
- 3 products account for ~40% of revenue (Pareto principle)
- Beauty and Sports categories show H2 2024 decline
- Category-specific price ranges and return rates

---

## Key Metrics Tracked

- **Total Revenue** — Overall business performance
- **Average Order Value (AOV)** — Basket size indicator
- **MoM Growth %** — Month-over-month revenue momentum
- **Return Rate by Category** — Quality and satisfaction indicator
- **Pareto Concentration** — Revenue dependency on top SKUs
- **H1 vs H2 Comparison** — Category health check

---

## Top 3 Findings

### 1. Revenue Concentration Risk
**Top 3 products drive 40%+ of total revenue.** Just 3 SKUs out of 50+ products account for nearly half of all sales. This creates inventory risk — stockouts of these products would immediately impact revenue.

### 2. Category Decline in H2 2024
**Beauty and Sports categories declined significantly in H2 2024 vs H1 2024.** This indicates shifting customer preferences or competitive pressure that requires immediate intervention.

### 3. High Apparel Return Rate
**Apparel return rate (12%) is 50% higher than the overall average (8%).** This erodes profitability and suggests issues with sizing, product descriptions, or quality expectations.

---

## Top 3 Recommendations

### 1. Double Down on Star Products *(Est. Impact: +8-12% revenue)*
Increase inventory depth and marketing spend on the top 3 revenue-driving products. Negotiate supplier discounts for bulk orders to improve margins.

### 2. Rescue Declining Categories *(Est. Impact: +5-8% revenue)*
Launch targeted promotions for Beauty and Sports in Q1 2025. Refresh product assortment and bundle with growing categories to cross-sell.

### 3. Reduce Apparel Return Rate *(Est. Impact: +3-5% margin)*
Add detailed size guides, improve product photography, and implement fit predictor tools. Returns cost ~15% of order value in shipping and processing.

**Total Estimated Revenue Impact: +16-25%**

---

## How to Run

```bash
# Step 1: Install dependencies
pip install -r requirements.txt

# Step 2: Generate the synthetic dataset
python data/generate_sample_data.py

# Step 3: Run the analysis notebook
jupyter notebook notebooks/ecommerce_analysis.ipynb

# Step 4: View generated charts
open charts/  # On Mac
# Or open the charts/ folder in your file explorer
```

---

## Project Structure

```
ecommerce-analysis/
├── data/
│   ├── raw/
│   │   └── sales.csv              # Generated synthetic data
│   └── generate_sample_data.py    # Data generation script
├── notebooks/
│   └── ecommerce_analysis.ipynb   # Main analysis notebook
├── charts/                         # Generated visualizations
│   ├── sales_trend.png
│   ├── top_products.png
│   └── category_comparison.png
├── slides/
│   └── presentation.txt            # Executive summary for presentation
├── README.md                       # This file
└── requirements.txt                # Python dependencies
```

---

## Skills Demonstrated

| Skill | Where It Shows Up |
|-------|-------------------|
| **Python / Pandas** | Data loading, cleaning, aggregation, time series analysis |
| **Matplotlib / Seaborn** | 3 publication-quality charts with annotations |
| **EDA Methodology** | Cleaning → Metrics → Deep Dive → Insights workflow |
| **Business Thinking** | Pareto analysis, H1 vs H2 comparison, revenue impact estimates |
| **Statistical Analysis** | Rolling averages, MoM growth, percentile-based outlier handling |
| **Communication** | Executive summary, slide text, annotated charts |
| **Error Handling** | Try/except on file I/O, cleaning logs |

---

## Charts Produced

### 1. Monthly Revenue Trend
Line chart showing 24-month revenue trajectory with 3-month rolling average, highest/lowest month annotations, and Q4 spikes highlighted.

### 2. Top 10 Products by Revenue
Horizontal bar chart color-coded by category with revenue labels. Shows the concentration of revenue in a few key products.

### 3. Category Performance H1 vs H2 2024
Grouped bar chart comparing first half vs second half of 2024 for each category, with percentage change indicators.

---

## What This Project Demonstrates

This is a **complete end-to-end analysis** that mirrors real business scenarios:

1. **Data Generation** — Realistic synthetic data with business patterns built in
2. **Data Cleaning** — Production-ready error handling and validation
3. **Business Metrics** — KPIs that stakeholders actually care about
4. **Statistical Analysis** — Pareto principle, trend detection, comparative analysis
5. **Visualization** — Publication-quality charts suitable for executive presentations
6. **Communication** — Clear findings tied to actionable recommendations with estimated impact

---

## Resume Bullet

> **E-commerce Revenue & Product Performance** *(Python, Pandas, Matplotlib)*  
> Analyzed 2,500+ synthetic sales records across 2 years; identified 3 SKUs driving 40% of revenue via Pareto analysis. Built automated monthly trend detection flagging MoM declines >5%. Produced 3 executive charts and a recommendation deck estimating 16–25% revenue uplift from category reallocation and return rate optimization.

---

## Next Steps

To extend this project:

1. **Add SQL analysis** — Show the same metrics using SQL queries
2. **Customer segmentation** — RFM analysis (Recency, Frequency, Monetary)
3. **Predictive modeling** — Forecast next quarter revenue using time series
4. **A/B test analysis** — Simulate a pricing experiment and measure impact
5. **Interactive dashboard** — Build a Streamlit app for stakeholders to explore

---

*Built for data analyst job applications — feel free to fork and customize for your portfolio.*
