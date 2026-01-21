import requests
from bs4 import BeautifulSoup
import pandas as pd
from urllib.parse import urljoin, quote

BASE = "https://vlist.in"

# 1️⃣ Get districts from state page
state_url = "https://vlist.in/state/27.html"
resp = requests.get(state_url)
soup = BeautifulSoup(resp.text, "html.parser")

district_links = []
for a in soup.select("a[href*='/district/']"):
    href = a["href"]
    district_name = a.text.strip()
    full_url = urljoin(BASE, href)
    if full_url not in [u for _, u in district_links]:
        district_links.append((district_name, full_url))

print("District count:", len(district_links))

data = []

# 2️⃣ Loop through districts
for district, dist_url in district_links:
    print("District:", district)
    dresp = requests.get(dist_url)
    dsoup = BeautifulSoup(dresp.text, "html.parser")

    # List all sub-district (taluka) links
    subdistrict_links = []
    for a in dsoup.select("a[href*='/sub-district/']"):
        href = a["href"]
        taluka = a.text.strip()
        full_sub_url = urljoin(BASE, href)
        if full_sub_url not in [u for _, u in subdistrict_links]:
            subdistrict_links.append((taluka, full_sub_url))

    print("  Talukas found:", len(subdistrict_links))

    # 3️⃣ Loop through talukas
    for taluka, sub_url in subdistrict_links:
        print("    Taluka:", taluka)
        sresp = requests.get(sub_url)
        ssoup = BeautifulSoup(sresp.text, "html.parser")

        # 4️⃣ Loop through villages in taluka
        for a in ssoup.select("a[href*='/village/']"):
            village_name = a.text.strip()
            village_url = urljoin(BASE, a["href"])
            data.append({
                "District": district,
                "Taluka": taluka,
                "Village": village_name,
                "Village URL": village_url
            })

print("Total villages collected:", len(data))

# 5️⃣ Save to Excel
df = pd.DataFrame(data)
df.to_excel("maharashtra_villages_full.xlsx", index=False)

print("Excel file created: maharashtra_villages_full.xlsx")
