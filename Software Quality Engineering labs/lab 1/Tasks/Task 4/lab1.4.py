from selenium import webdriver
import time

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://www.youtube.com/")
time.sleep(3)
print("Title:", driver.title)
print("URL:", driver.current_url)

driver.get("https://www.premed.pk/")
time.sleep(3)
print("Title:", driver.title)
print("URL:", driver.current_url)

driver.back()
time.sleep(2)
print("Title after going back ", driver.title)

driver.forward()
time.sleep(2)
print("Title after going forward", driver.title)

driver.refresh()
time.sleep(2)
print("Title after refreshing ", driver.title)

driver.quit()