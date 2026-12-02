
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com/automation-practice-form")

driver.find_element(By.ID, "firstName").send_keys("Deviya")
driver.find_element(By.ID, "lastName").send_keys("Kumari")
driver.find_element(By.ID, "userEmail").send_keys("deviya@example.com")
driver.find_element(By.XPATH, "//label[@for='gender-radio-2']").click()
driver.find_element(By.ID, "userNumber").send_keys("0312-3456789")

print(driver.find_element(By.ID, "firstName").get_attribute("value"))
print(driver.find_element(By.ID, "lastName").get_attribute("value"))
print(driver.find_element(By.ID, "userEmail").get_attribute("value"))
print("Gender: Female" if driver.find_element(By.ID, "gender-radio-2").is_selected() else "Gender not selected")
print(driver.find_element(By.ID, "userNumber").get_attribute("value"))

time.sleep(2)
driver.quit()
