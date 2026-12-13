import pandas as pd
from sqlalchemy import create_engine

# Read the cleaned CSV file
df = pd.read_csv("cleaned_sales.csv")

# Connect Python to MySQL
engine = create_engine(
    "mysql+pymysql://root:Mahesh12345678!@localhost:3306/retail_sales"
)

# Import dataset into MySQL
df.to_sql(
    name="sales",
    con=engine,
    if_exists="replace",
    index=False
)

print("Dataset imported successfully!")

# Test MySQL connection
with engine.connect() as connection:
    print("MySQL connection successful!")