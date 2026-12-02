from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://demoqa.com/automation-practice-form")

male = driver.find_element(By.ID, "gender-radio-1")
female = driver.find_element(By.ID, "gender-radio-2")

driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']").click()
print("Male Selected:", male.is_selected())

driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-2']").click()
print("Male Selected:", male.is_selected())
print("Female Selected:", female.is_selected())

driver.quit()