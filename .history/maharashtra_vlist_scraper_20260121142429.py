import requests
from bs4 import BeautifulSoup
import pandas as pd
from urllib.parse import urljoin

BASE = "https://villageinfo.in"
STATE_URL = "https://villageinfo.in/maharashtra.html"

print("Loading Maharashtra districts...")
resp = requests.get(STATE_URL)
soup = BeautifulSoup(resp.text, "html.parser")

district_links = []

# District links are inside ul > li > a
for a in soup.find_all("a", href=True):
    href = a["href"]
    text = a.get_text(strip=True)

    # District URLs look like: /maharashtra/ahmednagar.html
    if href.startswith("/maharashtra/") and href.endswith(".html") and href.count("/") == 2:
        district_links.append((text, urljoin(BASE, href)))

print("Total districts found:", len(district_links))

data = []

for district, dist_url in district_links:
    print("Processing district:", district)
    dresp = requests.get(dist_url)
    dsoup = BeautifulSoup(dresp.text, "html.parser")

    # Taluka links look like: /maharashtra/ahmednagar/shevgaon.html
    taluka_links = []
    for a in dsoup.find_all("a", href=True):
        href = a["href"]
        text = a.get_text(strip=True)

        if href.startswith("/maharashtra/") and href.count("/") == 3 and href.endswith(".html"):
            taluka_links.append((text, urljoin(BASE, href)))

    for taluka, tal_url in taluka_links:
        print("  Taluka:", taluka)
        tresp = requests.get(tal_url)
        tsoup = BeautifulSoup(tresp.text, "html.parser")

        # Village table rows
        table = tsoup.find("table")
        if not table:
            continue

        rows = table.find_all("tr")[1:]
        for row in rows:
            cols = row.find_all("td")
            if len(cols) >= 1:
                village = cols[0].get_text(strip=True)
                data.append({
                    "District": district,
                    "Taluka": taluka,
                    "Village": village
                })

print("Total villages collected:", len(data))

df = pd.DataFrame(data)
output_file = "Maharashtra_All_Villages.xlsx"
df.to_excel(output_file, index=False)

print("Excel created:", output_file)
