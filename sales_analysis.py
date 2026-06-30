"""
Sales Data Analysis & Visualization Project
Author: Lakshmi B
Purpose: Analyze retail sales data and identify business insights
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
from datetime import datetime, timedelta

# Set style for better-looking charts
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (14, 8)

print("=" * 60)
print("SALES DATA ANALYSIS PROJECT")
print("=" * 60)

# ========== STEP 1: LOAD OR CREATE DATA ==========
print("\n[Step 1] Loading data...")

# Try to load from Kaggle dataset
try:
    df = pd.read_csv('sales_data.csv')  # Download from Kaggle
    print(f"✓ Loaded {len(df)} records from sales_data.csv")
except FileNotFoundError:
    print("⚠ sales_data.csv not found. Creating sample data...")
    
    # Create sample sales data if file not available
    np.random.seed(42)
    regions = ['North', 'South', 'East', 'West']
    products = ['Product A', 'Product B', 'Product C', 'Product D', 'Product E']
    
    data = {
        'Date': [datetime(2024, 1, 1) + timedelta(days=x % 365) for x in range(5000)],
        'Region': np.random.choice(regions, 5000),
        'Product': np.random.choice(products, 5000),
        'Sales': np.random.randint(500, 5000, 5000),
        'Quantity': np.random.randint(1, 50, 5000),
        'Customer_Type': np.random.choice(['Retail', 'Wholesale'], 5000)
    }
    df = pd.DataFrame(data)
    print(f"✓ Created sample dataset with {len(df)} records")

# Display basic info
print(f"\nDataset Overview:")
print(f"  - Total Records: {len(df):,}")
print(f"  - Columns: {list(df.columns)}")
print(f"  - Date Range: {df['Date'].min()} to {df['Date'].max()}")

# ========== STEP 2: DATA CLEANING & ANALYSIS ==========
print("\n[Step 2] Analyzing data...")

# Basic statistics
total_sales = df['Sales'].sum()
avg_sales = df['Sales'].mean()
max_sales = df['Sales'].max()
min_sales = df['Sales'].min()

print(f"\nSales Statistics:")
print(f"  - Total Sales: ₹{total_sales:,.0f}")
print(f"  - Average Transaction: ₹{avg_sales:,.0f}")
print(f"  - Highest Sale: ₹{max_sales:,}")
print(f"  - Lowest Sale: ₹{min_sales:,}")

# ========== STEP 3: REGIONAL ANALYSIS ==========
print("\n[Step 3] Regional Performance...")

sales_by_region = df.groupby('Region')['Sales'].sum().sort_values(ascending=False)
quantity_by_region = df.groupby('Region')['Quantity'].sum()

print("\nSales by Region:")
for region, sales in sales_by_region.items():
    percentage = (sales / total_sales) * 100
    print(f"  - {region}: ₹{sales:,.0f} ({percentage:.1f}%)")

# Find underperforming region
min_region = sales_by_region.idxmin()
max_region = sales_by_region.idxmax()
gap_percentage = ((sales_by_region[max_region] - sales_by_region[min_region]) / sales_by_region[min_region]) * 100
print(f"\n💡 Insight: {max_region} outperforms {min_region} by {gap_percentage:.1f}%")

# ========== STEP 4: PRODUCT ANALYSIS ==========
print("\n[Step 4] Product Performance...")

sales_by_product = df.groupby('Product')['Sales'].sum().sort_values(ascending=False)
print("\nTop Products:")
for i, (product, sales) in enumerate(sales_by_product.items(), 1):
    percentage = (sales / total_sales) * 100
    print(f"  {i}. {product}: ₹{sales:,.0f} ({percentage:.1f}%)")

# ========== STEP 5: CUSTOMER TYPE ANALYSIS ==========
print("\n[Step 5] Customer Segment Analysis...")

sales_by_customer = df.groupby('Customer_Type')['Sales'].sum()
print("\nSales by Customer Type:")
for customer_type, sales in sales_by_customer.items():
    percentage = (sales / total_sales) * 100
    print(f"  - {customer_type}: ₹{sales:,.0f} ({percentage:.1f}%)")

# ========== STEP 6: CREATE VISUALIZATIONS ==========
print("\n[Step 6] Creating visualizations...")

# Create a figure with multiple subplots
fig, axes = plt.subplots(2, 2, figsize=(16, 12))
fig.suptitle('Sales Data Analysis Dashboard', fontsize=20, fontweight='bold', y=0.995)

# Chart 1: Sales by Region (Bar Chart)
ax1 = axes[0, 0]
colors_region = ['#2E86AB', '#A23B72', '#F18F01', '#C73E1D']
sales_by_region.plot(kind='bar', ax=ax1, color=colors_region, edgecolor='black', linewidth=1.5)
ax1.set_title('Sales by Region', fontsize=14, fontweight='bold', pad=15)
ax1.set_xlabel('Region', fontsize=12, fontweight='bold')
ax1.set_ylabel('Sales (₹)', fontsize=12, fontweight='bold')
ax1.tick_params(axis='x', rotation=45)
# Add value labels on bars
for i, v in enumerate(sales_by_region):
    ax1.text(i, v, f'₹{v/1000:.0f}K', ha='center', va='bottom', fontweight='bold')
ax1.grid(axis='y', alpha=0.3)

# Chart 2: Product Performance (Horizontal Bar)
ax2 = axes[0, 1]
colors_product = ['#06A77D', '#4D96FF', '#FFD23F', '#FF6B6B', '#8B5FFF']
sales_by_product.plot(kind='barh', ax=ax2, color=colors_product[:len(sales_by_product)], 
                      edgecolor='black', linewidth=1.5)
ax2.set_title('Top Products by Sales', fontsize=14, fontweight='bold', pad=15)
ax2.set_xlabel('Sales (₹)', fontsize=12, fontweight='bold')
ax2.tick_params(axis='x', labelsize=10)
# Add value labels
for i, v in enumerate(sales_by_product):
    ax2.text(v, i, f' ₹{v/1000:.0f}K', va='center', fontweight='bold')
ax2.grid(axis='x', alpha=0.3)

# Chart 3: Sales Distribution Pie Chart
ax3 = axes[1, 0]
sales_by_region.plot(kind='pie', ax=ax3, autopct='%1.1f%%', colors=colors_region,
                     startangle=90, textprops={'fontsize': 11, 'fontweight': 'bold'})
ax3.set_title('Regional Sales Distribution', fontsize=14, fontweight='bold', pad=15)
ax3.set_ylabel('')

# Chart 4: Customer Type Comparison
ax4 = axes[1, 1]
customer_data = sales_by_customer
colors_customer = ['#3498db', '#e74c3c']
customer_data.plot(kind='bar', ax=ax4, color=colors_customer, edgecolor='black', linewidth=1.5)
ax4.set_title('Sales by Customer Type', fontsize=14, fontweight='bold', pad=15)
ax4.set_xlabel('Customer Type', fontsize=12, fontweight='bold')
ax4.set_ylabel('Sales (₹)', fontsize=12, fontweight='bold')
ax4.tick_params(axis='x', rotation=45)
# Add value labels
for i, v in enumerate(customer_data):
    ax4.text(i, v, f'₹{v/1000:.0f}K', ha='center', va='bottom', fontweight='bold')
ax4.grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig('sales_dashboard.png', dpi=300, bbox_inches='tight')
print("✓ Saved: sales_dashboard.png")
plt.show()

# ========== STEP 7: ADDITIONAL ANALYSIS ==========
print("\n[Step 7] Advanced Insights...")

# Monthly trend (if date column exists)
if 'Date' in df.columns:
    df['Date'] = pd.to_datetime(df['Date'])
    df['Month'] = df['Date'].dt.to_period('M')
    monthly_sales = df.groupby('Month')['Sales'].sum()
    
    plt.figure(figsize=(14, 6))
    monthly_sales.plot(kind='line', marker='o', linewidth=2.5, markersize=8, color='#2E86AB')
    plt.title('Monthly Sales Trend', fontsize=16, fontweight='bold', pad=15)
    plt.xlabel('Month', fontsize=12, fontweight='bold')
    plt.ylabel('Sales (₹)', fontsize=12, fontweight='bold')
    plt.grid(alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('monthly_trend.png', dpi=300, bbox_inches='tight')
    print("✓ Saved: monthly_trend.png")
    plt.show()

# ========== STEP 8: EXPORT RESULTS ==========
print("\n[Step 8] Exporting data...")

# Save processed data
summary_stats = {
    'Metric': ['Total Sales', 'Average Sale', 'Total Transactions', 'Top Region', 'Top Product'],
    'Value': [
        f"₹{total_sales:,.0f}",
        f"₹{avg_sales:,.0f}",
        f"{len(df):,}",
        max_region,
        sales_by_product.idxmax()
    ]
}
summary_df = pd.DataFrame(summary_stats)
summary_df.to_csv('sales_summary.csv', index=False)
print("✓ Saved: sales_summary.csv")

# Save regional breakdown
sales_by_region.to_csv('sales_by_region.csv', header=['Sales'])
print("✓ Saved: sales_by_region.csv")

# ========== FINAL SUMMARY ==========
print("\n" + "=" * 60)
print("ANALYSIS COMPLETE!")
print("=" * 60)
print("\nFiles Created:")
print("  1. sales_dashboard.png - Main dashboard visualization")
print("  2. monthly_trend.png - Sales trend over time")
print("  3. sales_summary.csv - Summary statistics")
print("  4. sales_by_region.csv - Regional breakdown")
print("\n✓ Ready to upload to GitHub!")
print("=" * 60)