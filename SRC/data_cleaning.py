import pandas as pd

df = pd.read_csv("../DATA/product_sales.csv")

# Display first 10 rows
print(df.head(10))

# Total rows
print("Total Rows:", df.shape[0])

# Total columns
print("Total Columns:", df.shape[1])

# Column names
print(df.columns)

# Dataset information
df.info()
print(df.isnull().sum())
print("Total Missing Values:", df.isnull().sum().sum())

print(df[df.isnull().any(axis=1)].to_string())
print(df[df["Product"] == "Laptop"].to_string())
# Calculate Laptop median price
laptop_price = df[df["Product"] == "Laptop"]["Price"].median()

print("Laptop Median Price:", laptop_price)
df.loc[
    (df["Product"] == "Laptop") & (df["Price"].isnull()),
    "Price"
] = laptop_price
print(df.isnull().sum())
print(df[
    (df["Category"] == "Electronics") &
    (df["Price"] == 8500)
].to_string())
df.loc[
    (df["Category"] == "Electronics") &
    (df["Price"] == 8500) &
    (df["Product"].isnull()),
    "Product"
] = "Printer"

print(df.isnull().sum())
print(df[df["Product"] == "USB Cable"].to_string())

# Statistical analysis of USB Cable quantity
print(df[df["Product"] == "USB Cable"]["Quantity"].describe())
usb_quantity = df[df["Product"] == "USB Cable"]["Quantity"]

print("Mean:", usb_quantity.mean())
print("Median:", usb_quantity.median())
print("Mode:", usb_quantity.mode().tolist())
print("Total Duplicate Rows:", df.duplicated().sum())
print(df[df.duplicated(keep=False)].to_string())
# Remove duplicate records
df = df.drop_duplicates()


# Convert Date column into datetime
df["Date"] = pd.to_datetime(df["Date"])

# Verify data types
print(df.dtypes)

# Verify remaining duplicates
print("Remaining Duplicate Rows:", df.duplicated().sum())

# Count remaining rows
print("Total Rows After Cleaning:", df.shape[0])
# Convert Date column into datetime
df["Date"] = pd.to_datetime(df["Date"])

# Verify data types
print(df.dtypes)

print(df[df["Quantity"].dropna().reindex(df.index).mod(1).ne(0) & df["Quantity"].notna()])

# Convert Quantity into nullable integer
df["Quantity"] = df["Quantity"].astype("Int64")

# Verify data type
print(df["Quantity"].dtype)

# Calculate Gross Sales
df["Gross_Sales"] = df["Price"] * df["Quantity"]

# Display the calculated column
print(df[["Product", "Price", "Quantity", "Gross_Sales"]].head(10))

# Calculate Discount Amount
df["Discount_Amount"] = df["Gross_Sales"] * df["Discount_Percent"] / 100

# Display first 10 records
print(df[["Product", "Gross_Sales", "Discount_Percent", "Discount_Amount"]].head(10))


# Calculate Net Revenue
df["Net_Revenue"] = df["Gross_Sales"] - df["Discount_Amount"]

# Display first 10 records
print(df[["Product", "Gross_Sales", "Discount_Amount", "Net_Revenue"]].head(10))

# Validate numerical values
print("Invalid Prices:", (df["Price"] <= 0).sum())

print("Invalid Quantities:", (df["Quantity"] <= 0).sum())

print("Invalid Discounts:", ((df["Discount_Percent"] < 0) |
                            (df["Discount_Percent"] > 100)).sum())

print("Negative Revenue:", (df["Net_Revenue"] < 0).sum())

# Check repeated Order IDs
print("Repeated Order IDs:", df["Order_ID"].duplicated().sum())

# Check unique Order IDs
print("Unique Order IDs:", df["Order_ID"].nunique())

# Check remaining missing values
print(df.isnull().sum())

# Check final dataset size
print("Final Dataset Shape:", df.shape)


# Export cleaned dataset
df.to_csv("../OUTPUT/cleaned_sales.csv", index=False)

print("Cleaned dataset exported successfully!")
