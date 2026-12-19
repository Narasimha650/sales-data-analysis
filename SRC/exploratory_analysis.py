import pandas as pd
import numpy as np

# Load cleaned dataset
df = pd.read_csv("../OUTPUT/cleaned_sales.csv",
                 parse_dates=["Date"],
                 dtype={"Quantity": "Int64"})

print(df.head())
print("Dataset Shape:", df.shape)

# Calculate Total Gross Sales
total_gross_sales = df["Gross_Sales"].sum()

print("Total Gross Sales:", total_gross_sales)

print(f"Total Gross Sales: ₹{total_gross_sales:,.2f}")

# Calculate Total Discount
total_discount = df["Discount_Amount"].sum()

print(f"Total Discount: ₹{total_discount:,.2f}")

# Calculate Total Net Revenue
total_net_revenue = df["Net_Revenue"].sum()

print(f"Total Net Revenue: ₹{total_net_revenue:,.2f}")

# Verify revenue calculation
print("Revenue Validation:",
      np.isclose(total_gross_sales - total_discount,
                 total_net_revenue))

# Calculate Total Orders
total_orders = df["Order_ID"].nunique()

print("Total Orders:", total_orders)

# Calculate Total Units Sold
total_units_sold = df["Quantity"].sum()

print("Total Units Sold:", total_units_sold)

# Count orders with known revenue
valid_revenue_orders = df["Net_Revenue"].count()

# Calculate Average Order Value
average_order_value = total_net_revenue / valid_revenue_orders

print("Valid Revenue Orders:", valid_revenue_orders)
print(f"Average Order Value: ₹{average_order_value:,.2f}")


# Calculate Revenue Coverage
revenue_coverage = (valid_revenue_orders / total_orders) * 100

print(f"Revenue Coverage: {revenue_coverage:.2f}%")

# Product-wise revenue analysis
product_revenue = df.groupby("Product")["Net_Revenue"].sum(min_count=1)

print("\nProduct-wise Revenue:")
print(product_revenue)

# Sort products by revenue
product_revenue = product_revenue.sort_values(ascending=False)

print("\nProduct Revenue Ranking:")
print(product_revenue)

# Top 3 revenue-generating products
print("\nTop 3 Products:")
print(product_revenue.head(3))

# Calculate product revenue contribution
product_contribution = (product_revenue / total_net_revenue) * 100

print("\nProduct Revenue Contribution (%):")
print(product_contribution.round(2))

# Verify total contribution
print("Total Contribution:", product_contribution.sum().round(2))

# Category-wise revenue analysis
category_revenue = df.groupby("Category")["Net_Revenue"].sum(min_count=1)

category_revenue = category_revenue.sort_values(ascending=False)

print("\nCategory-wise Revenue:")
print(category_revenue)

# Category-wise revenue contribution
category_contribution = (category_revenue / total_net_revenue) * 100

print("\nCategory Revenue Contribution (%):")
print(category_contribution.round(2))


# Highest revenue-generating category
print("Top Category:", category_revenue.idxmax())

print(f"Highest Category Revenue: ₹{category_revenue.max():,.2f}")


# City-wise revenue analysis
city_revenue = df.groupby("City")["Net_Revenue"].sum(min_count=1)

city_revenue = city_revenue.sort_values(ascending=False)

print("\nCity-wise Revenue:")
print(city_revenue)

# City-wise order analysis
city_orders = df.groupby("City")["Order_ID"].nunique()

print("\nCity-wise Total Orders:")
print(city_orders)

# City-wise order analysis
city_orders = df.groupby("City")["Order_ID"].nunique()

print("Top Revenue City:", city_revenue.idxmax())

print(f"Highest City Revenue: ₹{city_revenue.max():,.2f}")

# Extract year and month
df["Year"] = df["Date"].dt.year
df["Month"] = df["Date"].dt.month_name()
df["Year_Month"] = df["Date"].dt.to_period("M")

print(df[["Date", "Year", "Month", "Year_Month"]].head(10))

# Monthly revenue analysis
monthly_revenue = df.groupby("Year_Month")["Net_Revenue"].sum(min_count=1)

monthly_revenue = monthly_revenue.sort_index()

print("\nMonthly Revenue:")
print(monthly_revenue)


# Highest revenue month
print("Best Revenue Month:", monthly_revenue.idxmax())
print(f"Highest Monthly Revenue: ₹{monthly_revenue.max():,.2f}")

# Lowest revenue month
print("Lowest Revenue Month:", monthly_revenue.idxmin())
print(f"Lowest Monthly Revenue: ₹{monthly_revenue.min():,.2f}")


# Month-over-month revenue growth
monthly_growth = monthly_revenue.pct_change(fill_method=None) * 100

print("\nMonthly Revenue Growth (%):")
print(monthly_growth.round(2))

# Sales channel revenue analysis
channel_revenue = df.groupby("Sales_Channel")["Net_Revenue"].sum(min_count=1)

print("\nSales Channel Revenue:")
print(channel_revenue)


# Sales channel order analysis
channel_orders = df.groupby("Sales_Channel")["Order_ID"].nunique()

print("\nSales Channel Orders:")
print(channel_orders)

# Sales channel contribution
channel_contribution = (channel_revenue / total_net_revenue) * 100

print("\nSales Channel Contribution (%):")
print(channel_contribution.round(2))

# Payment method popularity
payment_orders = df["Payment_Method"].value_counts()

print("\nPayment Method Orders:")
print(payment_orders)

# Payment method percentage
payment_percentage = df["Payment_Method"].value_counts(normalize=True) * 100

print("\nPayment Method Percentage:")
print(payment_percentage.round(2))

