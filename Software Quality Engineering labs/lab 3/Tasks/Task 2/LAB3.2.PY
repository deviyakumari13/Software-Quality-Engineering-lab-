from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://the-internet.herokuapp.com/checkboxes")

checkbox = driver.find_element(By.XPATH, "//input[1]")

print("Initial State:", checkbox.is_selected())

checkbox.click()
print("After First Click:", checkbox.is_selected())

checkbox.click()
print("After Second Click:", checkbox.is_selected())

driver.quit()