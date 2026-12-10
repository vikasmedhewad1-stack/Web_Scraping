from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://quotes.toscrape.com/")

quotes = driver.find_elements(By.CLASS_NAME, "quote")

for q in quotes:

    quote_text = q.find_element(By.CLASS_NAME, "text").text

    author = q.find_element(By.CLASS_NAME, "author").text

    print("Quote:", quote_text)
    print("Author:", author)
    print("----------------------")

driver.quit()