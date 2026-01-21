import pandas as pd
import requests
from io import StringIO

# Census India Village Directory CSV (All India)
url = "https://data.gov.in/files/OGD_India_Village_Directory_2011.csv"

print("Downloading village directory...")
response = requests.get(url)
csv_data = response.text

# Load into DataFrame
df = pd.read_csv(StringIO(csv_data))

# Column names thode alag ho sakte hain, isliye print karke dekho
print("Columns:", df.columns.tolist())

# Maharashtra filter
maha_df = df[df["State Name"].str.upper() == "MAHARASHTRA"]

# Keep only required columns
final_df = maha_df[["District Name", "Sub-District Name", "Village Name"]]

# Rename for Excel clarity
final_df.columns = ["District", "Taluka", "Village"]

# Save to Excel
output_file = "maharashtra_all_villages.xlsx"
final_df.to_excel(output_file, index=False)

print("Excel generated successfully:", output_file)
print("Total Villages:", len(final_df))
