import requests
from bs4 import BeautifulSoup
import pandas as pd
from urllib.parse import urljoin

BASE = "https://villageinfo.in"
STATE_PAGE = "https://villageinfo.in/maharashtra.html"

# Step 1: Get district links
print("Fetching district links...")
resp = requests.get(STATE_PAGE)
soup = BeautifulSoup(resp.text, "html.parser")

district_links = []
for a in soup.select("a[href*='/maharashtra/']"):
    href = a["href"]
    text = a.text.strip()
    # Only district links like "Ahmednagar", "Pune", etc.
    if text and "/maharashtra/" in href and href.count("/") == 2:
        district_links.append((text, urljoin(BASE, href)))

print("Total districts:", len(district_links))

data = []

# Step 2: Loop through each district
for district, dist_url in district_links:
    print(f"Processing district: {district}")
    dresp = requests.get(dist_url)
    dsoup = BeautifulSoup(dresp.text, "html.parser")

    # Get taluka links from district page
    taluka_links = []
    for a in dsoup.select("a[href*='/maharashtra/']"):
        href = a["href"]
        text = a.text.strip()
        if text and href.count("/") == 3:
            taluka_links.append((text, urljoin(BASE, href)))

    print(f"  Talukas found: {len(taluka_links)}")

    # Step 3: Loop through each taluka
    for taluka, tal_url in taluka_links:
        print(f"    Taluka: {taluka}")
        tresp = requests.get(tal_url)
        tsoup = BeautifulSoup(tresp.text, "html.parser")

        # Step 4: Extract villages in taluka
        for tr in tsoup.select("table tr"):
            cols = tr.find_all("td")
            if len(cols) >= 3:
                village = cols[0].text.strip()
                data.append({
                    "District": district,
                    "Taluka": taluka,
                    "Village": village
                })

print("Total villages collected:", len(data))

# Step 5: Save to Excel
df = pd.DataFrame(data)
output_file = "maharashtra_all_villages_infoin.xlsx"
df.to_excel(output_file, index=False)

print("Excel created:", output_file)
