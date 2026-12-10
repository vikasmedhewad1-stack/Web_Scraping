from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://realpython.github.io/fake-jobs/?utm_source=chatgpt.com")
JT1 = driver.find_element(By.CSS_SELECTOR, "h2")
CN1 = driver.find_element(By.CSS_SELECTOR, "h3")
JL1 = driver.find_element(By.CLASS_NAME, "location")


print("Website name :", driver.title)
print("Website URL :", driver.current_url)
print("First job :", JT1.text)
print("First Company name :", CN1.text)
print("First job location :", JL1.text)
print("ALL JOB'S UNDER")

jobs = driver.find_elements(By.TAG_NAME, "h2")
for job in jobs:
    print(job.text)

driver.quit()