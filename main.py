import pandas as pd

df=pd.read_csv("superstore_sales.csv")
print(df)
total_sales=df['Sales'].sum()
print(total_sales)
total_profit=df['Profit'].sum()
print(total_profit)
print(df.groupby('Category')['Sales'].sum())
print(df.groupby('Region')['Profit'].sum())
losses=df[df['Profit'] < 0]
print(losses[['Sub-Category','Profit']])
subcategory=df.groupby('Sub-Category')['Profit'].mean()
print(subcategory)
top_10_products = (
    df.groupby('Sub-Category')['Sales']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)
print(top_10_products)
print(df.groupby('Order Date')['Sales'].sum())
segment_sales = df.groupby('Segment')['Sales'].sum()
print(segment_sales)
print("Highest revenue segment:", segment_sales.idxmax())
print(df['Segment'].max())#if you only want to print highest revenue
df.to_csv("cleaned_sales.csv", index=False)