from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://demoqa.com/alerts")

driver.find_element(By.ID, "confirmButton").click()

alert = driver.switch_to.alert
print("Confirmation Popup:", alert.text)
alert.dismiss()

result = driver.find_element(By.ID, "confirmResult")
print("Cancelled Action:", result.text)

time.sleep(2)
driver.quit()

