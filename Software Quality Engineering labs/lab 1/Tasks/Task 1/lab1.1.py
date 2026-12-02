from selenium import webdriver
import time 

driver = webdriver.Chrome()
driver.get("https://www.youtube.com/")
print("Title:", driver.title)
print("URL:", driver.current_url)
time.sleep(7)

driver.get("https://www.premed.pk/")
print("Title:", driver.title)
print("URL:", driver.current_url)
time.sleep(7)

driver.get("https://www.python.org/downloads/")
print("Title:", driver.title)
print("URL:", driver.current_url)
time.sleep(7)

driver.back()
time.sleep(2)

driver.back()
time.sleep(2)

print("Back page title:", driver.title)

driver.forward()
time.sleep(2)
print("front page title:", driver.title)

driver.quit()