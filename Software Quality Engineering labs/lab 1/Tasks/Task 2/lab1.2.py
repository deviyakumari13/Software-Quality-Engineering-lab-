from selenium import webdriver
import time

driver = webdriver.Chrome()

driver.get("https://www.youtube.com/")
time.sleep(3)

driver.get("https://www.premed.pk/")
time.sleep(3)

driver.get("https://www.python.org/downloads")
time.sleep(3)

driver.back()
time.sleep(1)
driver.back()
time.sleep(1)

print("Title after going back twice:", driver.title)

driver.forward()
time.sleep(1)

print("Title after going forward:",driver.title)

driver.quit()