#importing libraries
import pandas as pd
import numpy as np

#reading the dataset
raw_df = pd.read_csv(r'C:\Users\kahki\projects\Employee-Analytics\input\HR-Employee-Attrition.csv')

#making a copy of the initial one
df = raw_df.copy()

#printing the shape and first 3 rows of the dataset
print("Shape:", df.shape)
print(df.head(3))

#standardizing the column names
df.columns = (
    df.columns.str.strip()
    .str.lower()
    .str.replace(r"[^a-z0-9]+", "_", regex=True)
    .str.strip("_")
)
print(list(df.columns))

#checking for missing values and duplicates
print("\nMissing values:\n", df.isna().sum()[df.isna().sum() > 0])
print("\nExact duplicate rows:", df.duplicated().sum())
print("This is to check.")
print(df.info())