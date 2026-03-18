"""
Generate realistic synthetic e-commerce sales data for portfolio analysis.
This script creates a CSV with 2,000+ rows of sales data spanning Jan 2023 - Dec 2024.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os

# Set seed for reproducibility
np.random.seed(42)
random.seed(42)

# Configuration
TOTAL_ROWS = 2500
OUTPUT_PATH = os.path.join(os.path.dirname(__file__), 'raw', 'sales.csv')

# Product categories and their price ranges
CATEGORY_CONFIG = {
    'Electronics': {'price_min': 800, 'price_max': 15000, 'products': [
        'Wireless Headphones Pro', 'Smart Watch Series X', 'Bluetooth Speaker',
        'Portable Charger 20000mAh', 'Gaming Mouse RGB', 'USB-C Hub',
        'Mechanical Keyboard', 'Webcam HD 1080p', 'Smart Home Hub',
        'Noise Cancelling Earbuds'
    ]},
    'Apparel': {'price_min': 200, 'price_max': 3000, 'products': [
        'Cotton T-Shirt Pack', 'Running Shoes', 'Denim Jacket',
        'Yoga Pants', 'Formal Shirt', 'Casual Sneakers',
        'Wool Sweater', 'Summer Dress', 'Athletic Shorts',
        'Leather Belt'
    ]},
    'Home & Kitchen': {'price_min': 300, 'price_max': 8000, 'products': [
        'Non-Stick Cookware Set', 'Coffee Maker', 'Air Fryer',
        'Vacuum Cleaner', 'Blender Pro', 'Rice Cooker',
        'Electric Kettle', 'Food Processor', 'Microwave Oven',
        'Induction Cooktop'
    ]},
    'Beauty': {'price_min': 150, 'price_max': 2500, 'products': [
        'Skincare Serum', 'Hair Dryer Pro', 'Makeup Palette',
        'Face Moisturizer', 'Shampoo & Conditioner Set', 'Electric Toothbrush',
        'Facial Cleansing Brush', 'Perfume Set', 'Nail Care Kit',
        'Anti-Aging Cream'
    ]},
    'Sports': {'price_min': 250, 'price_max': 5000, 'products': [
        'Yoga Mat Premium', 'Dumbbells Set', 'Tennis Racket',
        'Basketball', 'Fitness Tracker', 'Resistance Bands',
        'Treadmill Mat', 'Cycling Helmet', 'Swimming Goggles',
        'Gym Bag'
    ]}
}

# Star products that drive disproportionate revenue (Pareto principle)
STAR_PRODUCTS = [
    ('Electronics', 'Smart Watch Series X'),
    ('Electronics', 'Wireless Headphones Pro'),
    ('Home & Kitchen', 'Air Fryer')
]

# Cities and regions (Indian metros)
CITIES_REGIONS = {
    'Mumbai': 'West',
    'Delhi': 'North',
    'Bangalore': 'South',
    'Hyderabad': 'South',
    'Chennai': 'South',
    'Kolkata': 'East',
    'Pune': 'West',
    'Ahmedabad': 'West'
}

def generate_date():
    """Generate a random date between Jan 2023 and Dec 2024 with seasonal patterns."""
    start_date = datetime(2023, 1, 1)
    end_date = datetime(2024, 12, 31)
    
    # Generate random date with bias toward Q4 (festive season)
    days_range = (end_date - start_date).days
    
    # Create seasonal weights - Q4 gets more orders (Diwali/festive season)
    # Feb gets fewer orders
    weights = []
    for day_offset in range(days_range + 1):
        date = start_date + timedelta(days=day_offset)
        month = date.month
        
        if month in [10, 11, 12]:  # Q4 - festive season
            weight = 1.5
        elif month == 2:  # February - post-holiday dip
            weight = 0.6
        elif month in [6, 7, 8]:  # Summer months
            weight = 0.9
        else:
            weight = 1.0
        weights.append(weight)
    
    weights = np.array(weights)
    weights = weights / weights.sum()
    
    day_offset = np.random.choice(days_range + 1, p=weights)
    return start_date + timedelta(days=int(day_offset))

def generate_product_with_category():
    """Generate a product with category, with bias toward star products."""
    # 40% chance to pick from star products (they drive ~40% of revenue)
    if random.random() < 0.40:
        category, product = random.choice(STAR_PRODUCTS)
    else:
        category = random.choice(list(CATEGORY_CONFIG.keys()))
        product = random.choice(CATEGORY_CONFIG[category]['products'])
    
    return category, product

def generate_price(category):
    """Generate a price within category range with some distribution."""
    config = CATEGORY_CONFIG[category]
    # Use log-normal distribution for realistic price spread
    mean = (config['price_min'] + config['price_max']) / 2
    sigma = (config['price_max'] - config['price_min']) / 4
    price = np.random.lognormal(np.log(mean), 0.5)
    return round(np.clip(price, config['price_min'], config['price_max']), 2)

def generate_discount(date, category):
    """Generate discount percentage based on season and category."""
    month = date.month
    
    # Higher discounts during festive season
    if month in [10, 11]:
        base_discount = np.random.uniform(0.1, 0.35)
    elif month in [6, 7]:  # Mid-year sales
        base_discount = np.random.uniform(0.05, 0.25)
    else:
        base_discount = np.random.uniform(0, 0.20)
    
    # Beauty and Sports have higher discounts in H2 2024 (declining categories)
    if category in ['Beauty', 'Sports'] and date.year == 2024 and month >= 7:
        base_discount += 0.05
    
    return round(min(base_discount, 0.40), 2)

def generate_returned(date, category):
    """Generate return status (~8% overall rate with variations)."""
    base_return_rate = 0.08
    
    # Higher return rates for certain categories
    if category == 'Apparel':
        base_return_rate = 0.12
    elif category == 'Electronics':
        base_return_rate = 0.05
    
    # Slightly higher returns in H2 2024 for declining categories
    if category in ['Beauty', 'Sports'] and date.year == 2024 and date.month >= 7:
        base_return_rate += 0.03
    
    return random.random() < base_return_rate

def generate_customer_id():
    """Generate a unique customer ID."""
    return f'CUST_{random.randint(10000, 99999):05d}'

def generate_order_id():
    """Generate a unique order ID."""
    return f'ORD_{random.randint(100000, 999999):06d}'

def generate_quantity():
    """Generate order quantity with bias toward 1-2 items."""
    return np.random.choice([1, 1, 1, 2, 2, 3, 4, 5], p=[0.4, 0.15, 0.15, 0.15, 0.08, 0.04, 0.02, 0.01])

def generate_data():
    """Generate the complete synthetic dataset."""
    data = []
    used_order_ids = set()
    
    for i in range(TOTAL_ROWS):
        # Generate unique order ID
        while True:
            order_id = generate_order_id()
            if order_id not in used_order_ids:
                used_order_ids.add(order_id)
                break
        
        # Generate date with seasonal pattern
        order_date = generate_date()
        
        # Generate product with Pareto bias
        category, product_name = generate_product_with_category()
        
        # Generate price and quantity
        price = generate_price(category)
        quantity = generate_quantity()
        
        # Generate discount
        discount_pct = generate_discount(order_date, category)
        
        # Calculate revenue
        revenue = round(price * quantity * (1 - discount_pct), 2)
        
        # Generate location
        city = random.choice(list(CITIES_REGIONS.keys()))
        region = CITIES_REGIONS[city]
        
        # Generate customer
        customer_id = generate_customer_id()
        
        # Generate return status
        is_returned = generate_returned(order_date, category)
        
        # Generate product ID
        product_id = f'{category[:3].upper()}_{random.randint(100, 999):03d}'
        
        data.append({
            'order_id': order_id,
            'order_date': order_date.strftime('%Y-%m-%d'),
            'product_id': product_id,
            'product_name': product_name,
            'product_category': category,
            'price': price,
            'quantity': quantity,
            'discount_pct': discount_pct,
            'revenue': revenue,
            'city': city,
            'region': region,
            'customer_id': customer_id,
            'is_returned': is_returned
        })
    
    return pd.DataFrame(data)

def main():
    """Main function to generate and save the dataset."""
    print("Generating synthetic e-commerce sales data...")
    print(f"Target rows: {TOTAL_ROWS}")
    
    df = generate_data()
    
    # Ensure output directory exists
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    
    # Save to CSV
    df.to_csv(OUTPUT_PATH, index=False)
    
    print(f"\n✓ Generated {len(df)} rows of sales data")
    print(f"✓ Saved to: {OUTPUT_PATH}")
    print(f"\nDataset Overview:")
    print(f"  - Date range: {df['order_date'].min()} to {df['order_date'].max()}")
    print(f"  - Categories: {df['product_category'].nunique()}")
    print(f"  - Products: {df['product_name'].nunique()}")
    print(f"  - Total Revenue: ₹{df['revenue'].sum():,.2f}")
    print(f"  - Return Rate: {df['is_returned'].mean()*100:.1f}%")
    
    # Verify Pareto distribution
    product_revenue = df.groupby('product_name')['revenue'].sum().sort_values(ascending=False)
    top_3_revenue = product_revenue.head(3).sum()
    total_revenue = product_revenue.sum()
    pareto_pct = (top_3_revenue / total_revenue) * 100
    print(f"  - Top 3 products revenue share: {pareto_pct:.1f}%")
    
    # Check H2 2024 decline for Beauty and Sports
    df['order_date'] = pd.to_datetime(df['order_date'])
    df_2024 = df[df['order_date'].dt.year == 2024]
    h1_revenue = df_2024[df_2024['order_date'].dt.month <= 6].groupby('product_category')['revenue'].sum()
    h2_revenue = df_2024[df_2024['order_date'].dt.month > 6].groupby('product_category')['revenue'].sum()
    
    print(f"\n2024 H1 vs H2 Revenue by Category:")
    for cat in ['Beauty', 'Sports', 'Electronics', 'Apparel', 'Home & Kitchen']:
        if cat in h1_revenue.index and cat in h2_revenue.index:
            change = ((h2_revenue[cat] - h1_revenue[cat]) / h1_revenue[cat]) * 100
            print(f"  - {cat}: {change:+.1f}%")

if __name__ == '__main__':
    main()
