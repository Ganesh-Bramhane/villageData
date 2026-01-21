import pandas as pd
import requests
import re
import time
import ssl
import smtplib
from email.message import EmailMessage
from urllib.parse import urlparse, urljoin
from bs4 import BeautifulSoup

# ================= CONFIG =================

SERPER_API_KEY = "f69f73b7080d9a00f5463441f65a689e7d9ef1d5"
SENDER_EMAIL = "ganeshbramhane0700@gmail.com"
APP_PASSWORD = "PASTE_YOUR_GMAIL_APP_PASSWORD"

# ==========================================

df = pd.read_excel("companies.xlsx")
companies = df[" Company Name"].dropna().tolist()

BLACKLIST = [
    "wikipedia.org", "linkedin.com", "facebook.com", "twitter.com",
    "indiafilings.com", "crunchbase.com", "justdial.com", "1ngo.in",
    "neusourcestartup.com", "glassdoor.com", "naukri.com",
    "startupindia.gov.in", "tracxn.com"
]

EMAIL_REGEX = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
HR_KEYWORDS = ["hr", "career", "careers", "job", "jobs", "recruit", "talent", "hiring"]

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
    headers = {"X-API-KEY": SERPER_API_KEY, "Content-Type": "application/json"}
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

def find_careers_page(website):
    try:
        html = requests.get(website, timeout=10).text
        soup = BeautifulSoup(html, "html.parser")

        keywords = ["career", "job", "join", "hiring", "work", "opportunit",
                    "life-at", "team", "people", "vacancy", "opening", "apply"]

        for link in soup.find_all("a", href=True):
            text = link.text.lower()
            href = link["href"].lower()
            if any(k in text or k in href for k in keywords):
                return urljoin(website, link["href"])
    except:
        return None
    return None

def extract_emails(url):
    try:
        html = requests.get(url, timeout=10).text
        return set(re.findall(EMAIL_REGEX, html))
    except:
        return set()

def get_hr_email(website, careers_page=None):
    all_emails = set()

    all_emails.update(extract_emails(website))
    if careers_page:
        all_emails.update(extract_emails(careers_page))
    all_emails.update(extract_emails(urljoin(website, "/contact")))
    all_emails.update(extract_emails(urljoin(website, "/about")))

    hr_emails = []
    for email in all_emails:
        for key in HR_KEYWORDS:
            if key in email.lower():
                hr_emails.append(email)
                break

    if hr_emails:
        return hr_emails[0]
    elif all_emails:
        return list(all_emails)[0]
    else:
        return None

def send_job_email(to_email, company_name):
    msg = EmailMessage()
    msg["From"] = SENDER_EMAIL
    msg["To"] = to_email
    msg["Subject"] = f"Application for Software / Full Stack Developer – {company_name}"

    body = f"""
Dear Hiring Team,

I am writing to apply for an entry-level Software / Full-Stack Developer role at {company_name}.

I am an MCA final year student with hands-on experience in Java, Spring Boot, React, and Full-Stack Development through internships and live projects. I have worked on REST APIs, microservices, CI/CD pipelines, and production-level web applications.

I have attached my resume for your review. I would welcome the opportunity to discuss how I can contribute to your engineering team.

Best regards,
Ganesh Bramhane
Email: {SENDER_EMAIL}
"""

    msg.set_content(body)

    with open("resume.pdf", "rb") as f:
        msg.add_attachment(f.read(), maintype="application", subtype="pdf",
                           filename="Ganesh_Bramhane_Resume.pdf")

    context = ssl.create_default_context()
    with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
        server.login(SENDER_EMAIL, APP_PASSWORD)
        server.send_message(msg)

    print(f"Email sent to {to_email}")

# ================= MAIN EXECUTION =================

print("\n🚀 Automated HR Outreach Started\n")

for company in companies:
    print("Company:", company)

    website = get_website(company)
    print("Website:", website)

    careers = find_careers_page(website) if website else None
    print("Careers:", careers)

    hr_email = get_hr_email(website, careers) if website else None
    print("HR Email:", hr_email)

    if hr_email:
        send_job_email(hr_email, company)
        time.sleep(15)   # Anti-spam delay

    print("-" * 70)
