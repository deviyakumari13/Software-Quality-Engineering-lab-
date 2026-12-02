from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://practicetestautomation.com/practice-test-login/")

inputs = driver.find_elements(By.CSS_SELECTOR, "input[type='text']")

print("Number of text inputs:", len(inputs))

for element in inputs:
    print("Input name:", element.get_attribute("name"))
    print("Input ID:", element.get_attribute("id"))

driver.quit()
