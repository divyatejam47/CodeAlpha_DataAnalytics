import csv
import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

books = soup.find_all("article", class_="product_pod")
rows = []

for book in books:
    title = book.h3.a["title"]
    price_text = book.find("p", class_="price_color").text
    price_clean = price_text.replace("£", "").replace("Â", "").strip()
    rating = book.p["class"][1]
    availability = book.find("p", class_="instock availability").text.strip()

    rows.append([title, float(price_clean), rating, availability])

output_path = "books_dataset.csv"
with open(output_path, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["title", "price_gbp", "rating", "availability"])
    writer.writerows(rows)

print(f"Saved {len(rows)} rows to {output_path}")