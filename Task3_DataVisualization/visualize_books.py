import matplotlib.pyplot as plt
import pandas as pd

# 1. Load cleaned dataset from Task 2
df = pd.read_csv("cleaned_books_data.csv")

# 2. Chart 1: Count of books by rating
rating_order = ["One", "Two", "Three", "Four", "Five"]
rating_counts = df["rating"].value_counts().reindex(rating_order, fill_value=0)

plt.figure(figsize=(8, 5))
plt.bar(rating_counts.index, rating_counts.values)
plt.title("Books Count by Rating (Books to Scrape)")
plt.xlabel("Rating")
plt.ylabel("Number of Books")
plt.tight_layout()
plt.savefig("chart1_books_by_rating.png")
plt.close()

# 3. Chart 2: Average price by rating
avg_price_by_rating = (
    df.groupby("rating")["price_gbp"]
    .mean()
    .reindex(rating_order)
    .fillna(0)
)

plt.figure(figsize=(8, 5))
plt.bar(avg_price_by_rating.index, avg_price_by_rating.values)
plt.title("Average Book Price (GBP) by Rating")
plt.xlabel("Rating")
plt.ylabel("Average Price (£)")
plt.tight_layout()
plt.savefig("chart2_avg_price_by_rating.png")
plt.close()

# 4. Chart 3: Top 5 most expensive books
top_books = df.sort_values("price_gbp", ascending=False).head(5)
short_titles = [t[:28] + "..." if len(t) > 28 else t for t in top_books["title"]]

plt.figure(figsize=(9, 5))
plt.barh(short_titles[::-1], top_books["price_gbp"].values[::-1])
plt.title("Top 5 Most Expensive Books (£)")
plt.xlabel("Price (£)")
plt.ylabel("Book Title")
plt.tight_layout()
plt.savefig("chart3_top5_expensive_books.png")
plt.close()

# 5. Write visualization summary
top_book_row = top_books.iloc[0]
summary_lines = [
    "# Visualization Summary — Books to Scrape Dataset",
    "",
    "Source: https://books.toscrape.com/",
    "- `chart1_books_by_rating.png`: Shows how the 20 scraped books are distributed across star ratings.",
    "- `chart2_avg_price_by_rating.png`: Compares average GBP price across each rating tier.",
    f"- `chart3_top5_expensive_books.png`: Highlights the highest-priced books, led by {top_book_row['title']} (£{top_book_row['price_gbp']:.2f}).",
]

with open("visualization_summary.md", "w", encoding="utf-8") as file:
    file.write("\n".join(summary_lines))

print("Generated all 3 charts and visualization_summary.md")