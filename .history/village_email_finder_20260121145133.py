import pandas as pd
import requests
import re
import time

API_KEY = "f69f73b7080d9a00f5463441f65a689e7d9ef1d5"

EMAIL_REGEX = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

def search_email(village, taluka, district):
    query = f"Gram Panchayat {village} {taluka} {district} email"

    url = "https://google.serper.dev/search"
    headers = {
        "X-API-KEY": API_KEY,
        "Content-Type": "application/json"
    }
    payload = {"q": query}

    try:
        response = requests.post(url, headers=headers, json=payload)
        data = response.json()

        emails = set()

        for result in data.get("organic", []):
            link = result.get("link")
            try:
                page = requests.get(link, timeout=8).text
                found = re.findall(EMAIL_REGEX, page)
                for e in found:
                    if any(k in e.lower() for k in ["gp", "panchayat", "gram", village.lower()]):
                        emails.add(e)
            except:
                pass

        if emails:
            return list(emails)[0]
        else:
            return None
    except:
        return None


# Load your village Excel
df = pd.read_excel("Maharashtra_All_Villages.xlsx")

results = []

for i, row in df.iterrows():
    village = row["Village"]
    taluka = row["Taluka"]
    district = row["District"]

    print(f"Searching email for: {village}, {taluka}, {district}")
    email = search_email(village, taluka, district)

    results.append({
        "District": district,
        "Taluka": taluka,
        "Village": village,
        "Email": email
    })

    time.sleep(3)  # safe delay

# Save output
out_df = pd.DataFrame(results)
out_df.to_excel("Village_Emails.xlsx", index=False)

print("Done! Excel generated: Village_Emails.xlsx")
