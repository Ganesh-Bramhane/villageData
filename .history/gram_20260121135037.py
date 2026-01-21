import requests
from bs4 import BeautifulSoup
import pandas as pd
import re

# URL that lists Gram Panchayat + email info
url = "https://ahilyanagar.maharashtra.gov.in/en/gram-panchayats/"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

data = []

# Find the table rows
for tr in soup.find_all("tr"):
    tds = tr.find_all("td")
    if len(tds) >= 4:
        taluka = tds[1].get_text(strip=True)
        gp_name = tds[3].get_text(strip=True)
        email_text = tds[4].get_text(strip=True) if len(tds) > 4 else ""

        # Clean emails (some may be malformed)
        emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", email_text)

        if emails:
            data.append({
                "Taluka": taluka,
                "Gram Panchayat": gp_name,
                "Email": ", ".join(emails)
            })

# Save to Excel
df = pd.DataFrame(data)
df.to_excel("maharashtra_gram_panchayat_emails.xlsx", index=False)

print("Done — Excel generated:", len(df), "records")
