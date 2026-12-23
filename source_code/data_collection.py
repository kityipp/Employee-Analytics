import kagglehub
import pandas as pd

# Download latest version
path = kagglehub.dataset_download("ajinkyachintawar/employee-attrition-and-retention-analytics-dataset")

print("Path to dataset files:", path)
df= pd.read_csv(r'C:\Users\kahki\projects\Employee-Analytics\input\HR-Employee-Attrition.csv')
print(df.head())