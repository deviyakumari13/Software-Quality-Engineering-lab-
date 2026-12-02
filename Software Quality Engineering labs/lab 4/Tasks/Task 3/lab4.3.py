from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://demoqa.com/alerts")

name = "Deviya"

driver.find_element(By.ID, "promtButton").click()

alert = driver.switch_to.alert
print("Name Request:", alert.text)

alert.send_keys(name)
alert.accept()

result = driver.find_element(By.ID, "promptResult")
print("Submitted Information:", result.text)

if name in result.text:
    print("Verification Successful")

time.sleep(2)
driver.quit()

