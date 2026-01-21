import pandas as pd

# Downloaded Census Village Directory Excel (All India)
url = "https://censusindia.gov.in/nada/index.php/catalog/42561/download/48245/VD_2011_All_India.xlsx"

print("Downloading Census Village Directory...")

df = pd.read_excel(url)

# Columns check (first time)
print("Available Columns:", df.columns.tolist())

# Maharashtra filter
maha_df = df[df["State Name"].str.upper() == "MAHARASHTRA"]

# Select required columns
final_df = maha_df[["District Name", "Sub-district Name", "Village Name"]]

# Rename columns
final_df.columns = ["District", "Taluka", "Village"]

# Save to Excel
output_file = "maharashtra_all_villages.xlsx"
final_df.to_excel(output_file, index=False)

print("Excel Generated Successfully!")
print("File Name:", output_file)
print("Total Villages in Maharashtra:", len(final_df))
