# Task 2: Exploratory Data Analysis (EDA) Summary

## Dataset Overview
- Source file: `sales_data.csv` (10 rows, 7 columns)
- Columns: `order_id`, `product_category`, `product_name`, `price`, `quantity`, `rating`, `payment_method`
- Cleaned output: `cleaned_sales_data.csv` (with a new `total_amount` column calculated as `price * quantity`)

## Data Cleaning Steps
- Checked dataset dimensions, column data types, missing values, and duplicate rows.
- Filled the 2 missing values in the `rating` column with the column's average (mean) rating.
- Created a derived `total_amount` column (`price * quantity`) to measure revenue per order.

---

## Key Questions & Answers

Q1: Are there any missing values or data quality issues in the dataset?
A: Yes. The `rating` column had 2 missing entries (for Gel Pen Set and Storage Organizer). Filling them with the average rating (~4.33) kept all 10 records usable for analysis. Because every `order_id` is unique, pandas detected 0 exact duplicate rows, though Wireless Mouse appeared twice (`1001` and `1009`) with identical purchase details.

Q2: Which product category generated the highest total sales?
A:Electronics generated the highest revenue, followed by Home, with Stationery contributing the lowest total revenue.

Q3: What is the price range of products sold in this dataset? 
A:Individual item prices range from a minimum of 90 (Sticky Notes) to a maximum of 1,999 (Bluetooth Earbuds). Quantities per order range from 1 to 6 units, with lower-priced Stationery items generally bought in larger quantities.

Q4: Which product received the highest customer rating, and which received the lowest? 
A: Among the originally rated items, the Desk Lamp(Home) received the highest rating at 4.8, while the Ceramic Mug(Home) received the lowest rating at 3.9.

Q5: Which payment method is used most frequently by customers?
A:UPI is the most popular payment method in the dataset (5 orders), followed by Card(3 orders) and Cash (2 orders).


---

## Script Output Reference

--- 1. FIRST 5 ROWS ---
   order_id product_category     product_name  price  quantity  rating payment_method
0      1001      Electronics   Wireless Mouse    799         2     4.5            UPI
1      1002       Stationery  Spiral Notebook    120         5     4.2           Cash
2      1003      Electronics      USB-C Cable    399         3     4.0           Card
3      1004             Home        Desk Lamp   1299         1     4.8            UPI
4      1005       Stationery      Gel Pen Set    150         4     NaN            UPI

--- 2. ROWS AND COLUMNS ---
(10, 7)

--- 3. COLUMN INFO & DATA TYPES ---
<class 'pandas.DataFrame'>
RangeIndex: 10 entries, 0 to 9
Data columns (total 7 columns):
 #   Column            Non-Null Count  Dtype
---  ------            --------------  -----
 0   order_id          10 non-null     int64
 1   product_category  10 non-null     str
 2   product_name      10 non-null     str
 3   price             10 non-null     int64
 4   quantity          10 non-null     int64
 5   rating            8 non-null      float64
 6   payment_method    10 non-null     str
dtypes: float64(1), int64(3), str(3)
memory usage: 692.0 bytes
None

--- 4. MISSING VALUES & DUPLICATES ---
Missing values:
 order_id            0
product_category    0
product_name        0
price               0
quantity            0
rating              2
payment_method      0
dtype: int64
Duplicate rows: 0

--- 5. CLEANED DATA SUMMARY ---
         order_id        price  quantity     rating  total_amount
count    10.00000    10.000000  10.00000  10.000000      10.00000
mean   1005.50000   660.300000   2.90000   4.325000    1162.60000
std       3.02765   606.908935   1.66333   0.281859     495.31633
min    1001.00000    90.000000   1.00000   3.900000     540.00000
25%    1003.25000   187.250000   2.00000   4.125000     674.25000
50%    1005.50000   524.000000   2.50000   4.325000    1247.50000
75%    1007.75000   799.000000   3.75000   4.500000    1523.25000
max    1010.00000  1999.000000   6.00000   4.800000    1999.00000

--- 6. TOTAL SALES BY CATEGORY ---
product_category
Electronics    6392
Home           3494
Stationery     1740
Name: total_amount, dtype: int64

---
Note: Because `rating` had two missing values—`1005` and `1010`—the mean of the 8 existing ratings is `4.3375`, and `1001` and `1009` are identical except for `order_id`, so total sales by category is `Electronics: 5995`, `Home: 2896`, and `Stationery: 1800` when all 10 rows are kept.