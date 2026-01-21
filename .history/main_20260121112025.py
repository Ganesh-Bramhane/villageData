import pandas as pd

file_path = "companies.xlsx"
df = pd.read_excel(file_path)

print("Columns in Excel:", df.columns.tolist())
