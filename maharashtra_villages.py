import requests
from bs4 import BeautifulSoup
import pandas as pd
from urllib.parse import urljoin

base_url = "https://vlist.in"
state_url = "https://vlist.in/state/27.html"

print("Fetching district list...")
resp = requests.get(state_url)
soup = BeautifulSoup(resp.text, "html.parser")

data = []
district_links = []

# Collect district links
for a in soup.select("a[href^='/district/']"):
    href = a["href"]
    name = a.text.strip()
    district_links.append((name, urljoin(base_url, href)))

print("Total Districts found:", len(district_links))

for district, link in district_links:
    print("Processing district:", district)
    r2 = requests.get(link)
    s2 = BeautifulSoup(r2.text, "html.parser")

    # Some pages list villages directly in table rows
    # Rows usually look like: <tr><td>...</td><td>Taluka</td><td>Village name</td></tr>
    rows = s2.select("table tr")

    for row in rows[1:]:
        cols = row.find_all("td")
        if len(cols) >= 3:
            taluka = cols[0].text.strip()
            village = cols[1].text.strip()
            data.append({
                "District": district,
                "Taluka": taluka,
                "Village": village
            })

print("Total villages collected:", len(data))

df = pd.DataFrame(data)
output_file = "Maharashtra_Villages_List.xlsx"
df.to_excel(output_file, index=False)

print("✅ Excel file created:", output_file)
