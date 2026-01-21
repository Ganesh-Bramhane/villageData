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



from bs4 import BeautifulSoup
from urllib.parse import urljoin

def find_careers_page(website):
    try:
        html = requests.get(website, timeout=10).text
        soup = BeautifulSoup(html, "html.parser")

        keywords = ["career", "job", "join", "hiring", "work", "opportunit"]

        for link in soup.find_all("a", href=True):
            text = link.text.lower()
            href = link["href"].lower()

            if any(k in text or k in href for k in keywords):
                return urljoin(website, link["href"])

    except Exception as e:
        return None

    return None

print("\nFinding Careers Pages...\n")

for company in companies:
    website = get_website(company)
    careers = find_careers_page(website) if website else None
    print(company)
    print("Website:", website)
    print("Careers:", careers)
    print("-" * 60)
