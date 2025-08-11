
import pandas as pd
import matplotlib.pyplot as plt

# Load CSV file
df = pd.read_csv('sales_data.csv')

# Preview first rows
print("First 5 rows of the dataset:")
print(df.head())

# --- Data Analysis ---

# 1. Total Sales
total_sales = df['Sales'].sum()
print(f"\nTotal Sales: {total_sales}")

# 2. Sales by Category
sales_by_category = df.groupby('Category')['Sales'].sum()
print("\nSales by Category:")
print(sales_by_category)

# 3. Monthly Sales Trend
df['Date'] = pd.to_datetime(df['Date'])
df['Month'] = df['Date'].dt.to_period('M')
monthly_sales = df.groupby('Month')['Sales'].sum()

# --- Charts ---

# 1. Sales by Category
sales_by_category.plot(kind='bar', color='skyblue', edgecolor='black')
plt.title('Sales by Category')
plt.xlabel('Category')
plt.ylabel('Total Sales')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# 2. Monthly Sales Trend
monthly_sales.plot(kind='line', marker='o', color='green')
plt.title('Monthly Sales Trend')
plt.xlabel('Month')
plt.ylabel('Total Sales')
plt.grid(True)
plt.tight_layout()
plt.show()

# 3. Top 10 Products by Sales
top_products = df.groupby('Product')['Sales'].sum().nlargest(10)
top_products.plot(kind='bar', color='orange', edgecolor='black')
plt.title('Top 10 Products by Sales')
plt.xlabel('Product')
plt.ylabel('Sales')
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
