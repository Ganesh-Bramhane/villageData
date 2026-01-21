import pandas as pd

file_path = "companies.xlsx"   # your file name
df = pd.read_excel(file_path)

companies = df["Company Name"].dropna().tolist()

print("Total Companies:", len(companies))
for i, c in enumerate(companies, 1):
    print(i, c)
