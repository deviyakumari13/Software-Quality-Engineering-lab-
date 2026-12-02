from selenium import webdriver
import time

driver = webdriver.Chrome()
driver.get("https://www.premed.pk/")
time.sleep(4) 


title_before = driver.title
print("Title before refreshing:", title_before)


driver.refresh()
time.sleep(2) 

title_after = driver.title
print("title after refreshing:", title_after)

driver.quit()