from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome
driver.get("https://www.w3schools.com/html/html_forms.asp")

username1 = driver.find_element(By.ID, "username")
print("Username found using ID")

username2 = driver.find_element(By.NAME, "username")
print("Username found using NAME")

username3 = driver.find_element(By.XPATH, "//input[@id='username']")
print("Username found using XPATH")

driver.quit()