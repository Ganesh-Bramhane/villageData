from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time

# Setup browser
options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

# Direct Gram Panchayat Directory page (State-wise)
url = "https://egramswaraj.gov.in/panchayat_directory.jsp"
driver.get(url)

wait = WebDriverWait(driver, 20)

# Select State = Maharashtra
state_dropdown = wait.until(EC.presence_of_element_located((By.ID, "stateName")))
state_dropdown.send_keys("MAHARASHTRA")
time.sleep(2)

# Click Search
search_btn = driver.find_element(By.ID, "btnSearch")
search_btn.click()
time.sleep(10)

# Read table
rows = driver.find_elements(By.CSS_SELECTOR, "table tbody tr")

data = []

for row in rows:
    cols = row.find_elements(By.TAG_NAME, "td")
    if len(cols) >= 6:
        district = cols[1].text.strip()
        taluka = cols[2].text.strip()
        gp_name = cols[3].text.strip()
        email = cols[5].text.strip()

        data.append([district, taluka, gp_name, email])

# Save to Excel
df = pd.DataFrame(data, columns=["District", "Taluka", "Gram Panchayat", "Official Email"])
df.to_excel("maharashtra_gram_panchayat_emails.xlsx", index=False)

print("Excel Generated Successfully with", len(df), "records")

driver.quit()
