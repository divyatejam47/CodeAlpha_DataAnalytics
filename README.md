# CodeAlpha Data Analytics Internship Project

This repository contains my completed tasks for the CodeAlpha Data Analytics Internship. All analysis and visualizations are performed on a real, public online dataset scraped from Books to Scrape (https://books.toscrape.com/).

## Dataset Source
Website: https://books.toscrape.com/
Records Extracted: 20 book entries
Columns: title, price_gbp, rating, availability

## Project Structure and Steps

### Step 1: Task 1 - Web Scraping
Folder: Task1_WebScraping/
1. scrape_books.py extracts book details (title, price, rating, and stock availability) from https://books.toscrape.com/ using Python (requests and BeautifulSoup).
2. books_dataset.csv stores the raw extracted dataset.

### Step 2: Task 2 - Exploratory Data Analysis (EDA)
Folder: Task2_EDA/
1. books_dataset.csv is the input dataset copied from Task 1.
2. eda_books.py checks missing values, maps text ratings to numeric values (1 to 5), and computes summary statistics.
3. cleaned_books_data.csv stores the processed dataset with the rating_num column.
4. eda_summary.md contains the key findings (total records, average price, highest and lowest priced books, and rating counts).

### Step 3: Task 3 - Data Visualization
Folder: Task3_DataVisualization/
1. cleaned_books_data.csv is the input dataset copied from Task 2.
2. visualize_books.py generates three charts using matplotlib and pandas.
3. chart1_books_by_rating.png shows the count of books by star rating.
4. chart2_avg_price_by_rating.png shows the average book price (GBP) by rating.
5. chart3_top5_expensive_books.png shows the top 5 most expensive books.
6. visualization_summary.md summarizes the visual insights.

## Tools Used
- Python (requests, BeautifulSoup, pandas, matplotlib)
- Visual Studio Code
- GitHub
