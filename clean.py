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

df = df.dropna(subset=['order_id', 'order_date']).copy()

quantity_mean = df.loc[df['quantity_sold'] != 9999, 'quantity_sold'].mean()
df['quantity_sold'] = df['quantity_sold'].fillna(quantity_mean)

print("Shape after cleaning:", df.shape)
print(df[['order_id', 'order_date', 'quantity_sold']].isnull().sum())