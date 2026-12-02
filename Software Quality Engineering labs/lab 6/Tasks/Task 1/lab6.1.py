
from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.get("https://www.wikipedia.org")
driver.maximize_window()
time.sleep(2)
driver.save_screenshot("wikipedia.png")
print("Wikipedia screenshot saved")

driver.get("https://www.google.com")
time.sleep(2)
driver.save_screenshot("google.png")
print("Google screenshot saved")

driver.get("https://www.python.org")
time.sleep(2)
driver.save_screenshot("python.png")
print("Python screenshot saved")

driver.quit()
