import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Load the cleaned dataset from Task 2
df = pd.read_csv("cleaned_sales_data.csv")

# Chart 1: Total Sales by Product Category (Bar Chart)
category_sales = df.groupby("product_category")["total_amount"].sum().sort_values(ascending=True)

plt.figure(figsize=(8, 5))
plt.barh(category_sales.index, category_sales.values)
plt.title("Total Sales by Product Category")
plt.xlabel("Total Sales Amount")
plt.ylabel("Product Category")
plt.tight_layout()
plt.savefig("chart1_sales_by_category.png", dpi=150)
plt.close()

# Chart 2: Order Count by Payment Method (Bar Chart)
payment_counts = df["payment_method"].value_counts()

plt.figure(figsize=(7, 4.5))
plt.bar(payment_counts.index, payment_counts.values)
plt.title("Orders by Payment Method")
plt.xlabel("Payment Method")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("chart2_orders_by_payment.png", dpi=150)
plt.close()

# Chart 3: Total Sales per Individual Product (Horizontal Bar Chart)
product_sales = df.groupby("product_name")["total_amount"].sum().sort_values(ascending=True)

plt.figure(figsize=(8, 5))
plt.barh(product_sales.index, product_sales.values)
plt.title("Total Sales by Product")
plt.xlabel("Total Sales Amount")
plt.ylabel("Product Name")
plt.tight_layout()
plt.savefig("chart3_sales_by_product.png", dpi=150)
plt.close()

print("Charts saved successfully!")