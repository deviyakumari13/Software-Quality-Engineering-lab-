from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    driver.get("https://www.python.org/")

    header = driver.find_element(By.TAG_NAME, "header")
    header.screenshot("header_screenshot.png")

    print("Header screenshot saved.")

finally:
    driver.quit()
