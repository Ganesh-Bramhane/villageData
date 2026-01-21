from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
import pandas as pd

driver = webdriver.Chrome()
driver.get("https://egramswaraj.gov.in")

time.sleep(5)

driver.find_element(By.LINK_TEXT, "Panchayat Directory").click()
time.sleep(5)

driver.find_element(By.LINK_TEXT, "Gram Panchayat").click()
time.sleep(5)

state_dropdown = driver.find_element(By.ID, "state")
state_dropdown.send_keys("MAHARASHTRA")
state_dropdown.send_keys(Keys.ENTER)

time.sleep(3)

search_button = driver.find_element(By.ID, "btnSearch")
search_button.click()
time.sleep(10)

rows = driver.find_elements(By.CSS_SELECTOR, "table tbody tr")

data = []

for row in rows:
    cols = row.find_elements(By.TAG_NAME, "td")
    if len(cols) >= 6:
        district = cols[1].text
        block = cols[2].text
        gp_name = cols[3].text
        email = cols[5].text

        data.append([district, block, gp_name, email])

df = pd.DataFrame(data, columns=["District", "Taluka", "Gram Panchayat", "Official Email"])
df.to_excel("maharashtra_gram_panchayat_emails.xlsx", index=False)

print("Excel Generated:", len(df), "records")

driver.quit()
