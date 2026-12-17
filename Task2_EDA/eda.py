import pandas as pd

# Step 1: Load the CSV file
df = pd.read_csv("sales_data.csv")

print("--- 1. FIRST 5 ROWS ---")
print(df.head())

print("\n--- 2. ROWS AND COLUMNS ---")
print(df.shape)

print("\n--- 3. COLUMN INFO & DATA TYPES ---")
print(df.info())

print("\n--- 4. MISSING VALUES & DUPLICATES ---")
print("Missing values:\n", df.isnull().sum())
print("Duplicate rows:", df.duplicated().sum())

# Step 2: Clean the data
# Remove duplicate rows
df_clean = df.drop_duplicates().copy()

# Fill missing rating values with the average rating
df_clean["rating"] = df_clean["rating"].fillna(df_clean["rating"].mean())

# Create a total_amount column (price * quantity)
df_clean["total_amount"] = df_clean["price"] * df_clean["quantity"]

print("\n--- 5. CLEANED DATA SUMMARY ---")
print(df_clean.describe())

print("\n--- 6. TOTAL SALES BY CATEGORY ---")
print(df_clean.groupby("product_category")["total_amount"].sum())

# Step 3: Save the cleaned dataset
df_clean.to_csv("cleaned_sales_data.csv", index=False)
print("\nSaved cleaned_sales_data.csv successfully!")