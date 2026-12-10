from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()

driver.get("https://www.selenium.dev/selenium/web/web-form.html?utm_source=chatgpt.com")

text_box = driver.find_element(By.NAME, "my-text")
text_box.send_keys("Vikas")

password_box = driver.find_element(By.NAME, "my-password")
password_box.send_keys("Vnm@0297")

hidden_password = "*" * len(password_box.get_attribute("value"))

print("text entered :", text_box.get_attribute("value"))
print("Password entered:", hidden_password)
print("page title :", driver.title)

submit_button = driver.find_element(By.TAG_NAME, "button")
submit_button.click()

print("Successfully Submitted!")
time.sleep(5)