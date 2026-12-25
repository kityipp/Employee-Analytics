from pathlib import Path
import pandas as pd

INPUT_DIR = Path(r"C:\Users\kahki\projects\Employee-Analytics\input")
RAW_FILE = INPUT_DIR / "HR-Employee-Attrition.csv"
OUT_CSV = INPUT_DIR / "HR-Employee-Attrition_cleaned.csv"

FAKE_NULLS = {"", "na", "n/a", "none", "null", "unknown", "nan", "?"}
ATTRITION_MAP = {"yes": "Yes", "y": "Yes", "no": "No", "n": "No"}

df = pd.read_csv(RAW_FILE, dtype=str)

# Standardize column names to snake_case
df.columns = (
    df.columns.str.strip()
    .str.lower()
    .str.replace(r"[^a-z0-9]+", "_", regex=True)
    .str.strip("_")
)

# Drop exact duplicates
df = df.drop_duplicates().reset_index(drop=True)

# Clean string columns (trim whitespace, collapse spaces, normalize fake nulls)
for col in df.select_dtypes(include=["object", "string"]).columns:
    if col == "age":
        continue
    s = df[col].astype("string").str.strip().str.replace(r"\s+", " ", regex=True)
    df[col] = s.where(~s.str.lower().isin(FAKE_NULLS), other=pd.NA)

# Keep only valid Yes/No rows in attrition
attrition_clean = df["attrition"].str.lower().replace(ATTRITION_MAP)
df = df.loc[attrition_clean.isin(["Yes", "No"])].copy()
df["attrition"] = attrition_clean.loc[df.index]

# Normalize categorical casing
for col in ["businesstravel", "department", "educationfield", "gender", "jobrole", "maritalstatus"]:
    if col in df.columns:
        df[col] = df[col].str.title()

if "overtime" in df.columns:
    df["overtime"] = df["overtime"].str.lower().replace({"y": "yes", "n": "no"})

if "over18" in df.columns:
    df["over18"] = df["over18"].str.upper()

# Drop rows with missing values in the audited columns
key_cols = [
    c for c in [
        "attrition", "businesstravel", "department", "educationfield",
        "gender", "jobrole", "maritalstatus", "over18", "overtime", "age",
    ] if c in df.columns
]
df = df.dropna(subset=key_cols).copy()

# Convert age to integer
df["age"] = pd.to_numeric(df["age"], errors="raise").astype("Int64")

# Save CSV only
df.to_csv(OUT_CSV, index=False)
print(f"Saved: {OUT_CSV} | shape={df.shape}")