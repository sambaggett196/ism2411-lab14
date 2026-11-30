# Self-Assessment Questions
# 1. Flag feels like the most ambiguous cleaning decision. The flag keeps the row and marks it as questionable, but it still has to be decided whether it counts in each total. Additional information I would want is invoices, payments, and shipping records to show what happened.
# 2. Yes, all of my comments make sense, to where if someone read my dataset they would understand why I made each decision.
# 3. After running describe(), the most important thing I noticed about the dataset was that 3 rows out of almost 7,000 majorly distorted the result. 

# Exercise 1
import pandas as pd

df = pd.read_csv('data/messy_sales.csv')

df.info()
print(df.isnull().sum())

# Unit price is stored as a string but should be a float.
# The values contain "$", and some contain commas.
# Order date is stored as a string, but should be a datetime object.

# Exercise 2:
df.columns = df.columns.str.lower().str.replace(' ', '_')
print(df.columns.tolist())

# Exercise 3:
print("Shape before cleaning:", df.shape)


df['order_date'] = df['order_date'].replace(['TBD', 'unknown', '00/00/0000'], pd.NA)
# order_date: "TBD", "unknown", "00/00/0000", aren't valid dates, but pandas doesn't count them as missing so you have to mark them as missing so they get dropped.

df = df.dropna(subset=['order_id', 'order_date']).copy()
# order_id and order_date: these are essential for identifying unique orders and when it happened. Filling them would mean making up false data, so drop those rows.

quantity_mean = df.loc[df['quantity_sold'] != 9999, 'quantity_sold'].mean()
df['quantity_sold'] = df['quantity_sold'].fillna(quantity_mean)
# quantity_sold: about 2% of the original values are missing, so you fill with the mean to keep those rows. Leave 9999 out of the calculation because it represents a placeholder value that inflates the mean.

print("Shape after cleaning:", df.shape)
print(df[['order_id', 'order_date', 'quantity_sold']].isnull().sum())

# Exercise 4:
df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')
print("Dates that became NaT:", df['order_date'].isna().sum())

df['unit_price'] = (df['unit_price'].str.replace('$', '', regex=False).str.replace(',', '', regex=False).astype(float))

df['quantity_sold'] = df['quantity_sold'].astype(int)
df['revenue'] = (df['unit_price'] * df['quantity_sold']).round(2)

print(df.dtypes)

# Exercise 5:
print("Duplicate rows:", df.duplicated().sum())

print("Shape before removing duplicates:", df.shape)
df = df.drop_duplicates()
print("Shape after removing duplicates:", df.shape)
print("Duplicates remaining:", df.duplicated().sum())

# Exercise 6:
print("Shape before:", df.shape)
df = df[df['quantity_sold'] != 9999].copy()
print("Shape after:", df.shape)

print(df.describe())
# quantity_sold has a min of 0.00. This could be because of cancelled orders or entry error and can be double checked with a sales record.
# unit_price has a median of 39.00 but a mean of 168.21. This could be because most of the items sold are at a low price, while a few expensive items pull the mean upward.

# Drop the rows with a quantity of 9999. It's a place holder, not a real order, so keeping it inflates the quantity and revenue results.

# Exercise 7:
from pathlib import Path

Path('data').mkdir(exist_ok=True)

df.to_csv('data/clean_sales.csv', index=False)

print("Without parse dates:")
pd.read_csv('data/clean_sales.csv').info()

df = pd.read_csv('data/clean_sales.csv', parse_dates=['order_date'])
print("With parse dates:")
df.info()