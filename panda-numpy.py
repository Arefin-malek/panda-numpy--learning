import pandas as pd
import numpy as np

# Step 1: Load the data
data = pd.read_csv("sales_data.csv")
print("Raw Data:")
print(data, "\n")

# Data Cleaning
# Convert 'Discount' to numeric
data["Discount"] = pd.to_numeric(data["Discount"], errors="coerce")

# Replace missing Sales/Profit with mean values
data["Sales"].fillna(data["Sales"].mean(), inplace=True)
data["Profit"].fillna(data["Profit"].mean(), inplace=True)

# Replace invalid 0 sales with average sales
data.loc[data["Sales"] == 0, "Sales"] = data["Sales"].mean()

# Replace missing discount with median
data["Discount"].fillna(data["Discount"].median(), inplace=True)

print("Cleaned Data:")
print(data, "\n")

# Add new computed columns
data["Profit Margin (%)"] = np.round((data["Profit"] / data["Sales"]) * 100, 2)
data["Discount Category"] = np.where(data["Discount"] > 10, "High", "Low")

# Group-wise summary
region_summary = data.groupby("Region").agg({
    "Sales": "sum",
    "Profit": "sum",
    "Discount": "mean",
    "Profit Margin (%)": "mean"
}).round(2)

# Step 5: Find best and worst performing regions
best_region = region_summary["Profit"].idxmax()
worst_region = region_summary["Profit"].idxmin()

# Step 6: Output summaries
print("Region-wise Summary:")
print(region_summary, "\n")

print(f"Best Region (by Profit): {best_region}")
print(f"Worst Region (by Profit): {worst_region}\n")

# Step 7: Save cleaned data
data.to_csv("cleaned_sales_data.csv", index=False)
print("Cleaned data saved as 'cleaned_sales_data.csv'")
