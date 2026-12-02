from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://demoqa.com/alerts")

driver.find_element(By.ID, "confirmButton").click()

confirmation = driver.switch_to.alert
print("Alert on Accept:", confirmation.text)
confirmation.accept()

response = driver.find_element(By.ID, "confirmResult")
print("Accepted Response:", response.text)

driver.find_element(By.ID, "confirmButton").click()

confirmation = driver.switch_to.alert
print("Alert on Dismiss:", confirmation.text)
confirmation.dismiss()

response = driver.find_element(By.ID, "confirmResult")
print("Dismissed Response:", response.text)

time.sleep(2)
driver.quit()

