import pandas as pd
import requests
import re
from urllib.parse import urlparse, urljoin
from bs4 import BeautifulSoup

API_KEY = "f69f73b7080d9a00f5463441f65a689e7d9ef1d5"

# ---------------- STEP 1: Read Companies ----------------
df = pd.read_excel("companies.xlsx")
companies = df[" Company Name"].dropna().tolist()

# ---------------- STEP 2: Website Finder (Fixed) ----------------

BLACKLIST = [
    "wikipedia.org", "linkedin.com", "facebook.com", "twitter.com",
    "indiafilings.com", "crunchbase.com", "justdial.com", "1ngo.in",
    "neusourcestartup.com", "glassdoor.com", "naukri.com",
    "startupindia.gov.in", "tracxn.com"
]

def clean_name(name):
    return re.sub(r'[^a-zA-Z0-9]', '', name.lower().split()[0])

def is_valid_domain(url, company):
    domain = urlparse(url).netloc.lower()

    for bad in BLACKLIST:
        if bad in domain:
            return False

    key = clean_name(company)
    return key in domain

def get_website(company):
    url = "https://google.serper.dev/search"
    headers = {
        "X-API-KEY": API_KEY,
        "Content-Type": "application/json"
    }
    payload = {"q": f"{company} official website"}

    response = requests.post(url, headers=headers, json=payload)
    data = response.json()

    if "organic" not in data:
        return None

    for result in data["organic"][:10]:
        link = result["link"]
        if is_valid_domain(link, company):
            return link

    return None

# ---------------- STEP 3: Careers Page Finder ----------------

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

    except:
        return None

    return None

# ---------------- MAIN EXECUTION ----------------

print("\n🔍 Finding Official Websites & Careers Pages\n")

for company in companies:
    website = get_website(company)
    careers = find_careers_page(website) if website else None

    print("Company :", company)
    print("Website :", website)
    print("Careers :", careers)
    print("-" * 60)
