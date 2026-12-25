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

cols = [
    "attrition",
    "businesstravel",
    "department",
    "educationfield",
    "gender",
    "jobrole",
    "maritalstatus",
    "over18",
    "overtime",
    "age",
]

for col in cols:
    print(f"This is to check missing values in {col}:")
    print(df[col].isna().sum())
    print(f"Unique values in {col}:")
    print(df[col].nunique())

print(df["attrition"].value_counts(dropna=False))
bad_idx = df.index[~df["attrition"].isin(["Yes", "No"])]
df = df.drop(index=bad_idx)
print("Print after dropping bad values in attrition column:")
print(df["attrition"].value_counts(dropna=False))

cols_to_check = [
    "businesstravel",
    "department",
    "educationfield",
    "gender",
    "jobrole",
    "maritalstatus",
    "over18",
    "overtime",
]

print(df[cols_to_check].isna().sum())

print("Checking the 'age' column:")
print("dtype:", df["age"].dtype)
print("nunique:", df["age"].nunique(dropna=False))
print(df["age"].value_counts(dropna=False).sort_index())

df["age"] = pd.to_numeric(df["age"], errors="raise").astype("Int64")
print("dtype:", df["age"].dtype)
print("Missing:", df["age"].isna().sum())
print(df["age"].describe())