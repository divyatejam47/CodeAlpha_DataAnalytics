import pandas as pd

# 1. Load the dataset copied from Task1_WebScraping
df = pd.read_csv("books_dataset.csv")

# 2. Convert text ratings to numbers (1 to 5)
rating_map = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5,
}
df["rating_num"] = df["rating"].map(rating_map)

# 3. Basic checks
print("Shape:", df.shape)
print("\nMissing values:\n", df.isna().sum())
print("\nPrice summary:\n", df["price_gbp"].describe())

# 4. Compute key insights
avg_price = df["price_gbp"].mean()
max_book = df.loc[df["price_gbp"].idxmax()]
min_book = df.loc[df["price_gbp"].idxmin()]
rating_counts = df["rating"].value_counts()

# 5. Save cleaned CSV
df.to_csv("cleaned_books_data.csv", index=False)

# 6. Write summary report
summary_lines = [
    "# EDA Summary — Books to Scrape Dataset",
    "",
    "Source: https://books.toscrape.com/",
    f"- Total records: {len(df)}",
    f"- Missing values: {int(df.isna().sum().sum())}",
    f"- Average price (GBP): {avg_price:.2f}",
    f"- Most expensive book: {max_book['title']} (£{max_book['price_gbp']:.2f})",
    f"- Least expensive book: {min_book['title']} (£{min_book['price_gbp']:.2f})",
    "",
    "## Rating Counts",
]
for rating_label, count in rating_counts.items():
    summary_lines.append(f"- {rating_label}: {count}")

with open("eda_summary.md", "w", encoding="utf-8") as file:
    file.write("\n".join(summary_lines))

print("\nSaved cleaned_books_data.csv and eda_summary.md")