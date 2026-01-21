import pandas as pd
import requests

API_KEY = "f69f73b7080d9a00f5463441f65a689e7d9ef1d5"

# Step 1: Read companies
df = pd.read_excel("companies.xlsx")
companies = df[" Company Name"].dropna().tolist()

def get_website(company):
    url = "https://google.serper.dev/search"
    headers = {
        "X-API-KEY": API_KEY,
        "Content-Type": "application/json"
    }
    payload = {
        "q": f"{company} official website"
    }

    response = requests.post(url, headers=headers, json=payload)
    data = response.json()

    if "organic" in data and len(data["organic"]) > 0:
        return data["organic"][0]["link"]
    else:
        return None

print("Finding official websites...\n")

for company in companies:
    website = get_website(company)
    print(company, "→", website)
