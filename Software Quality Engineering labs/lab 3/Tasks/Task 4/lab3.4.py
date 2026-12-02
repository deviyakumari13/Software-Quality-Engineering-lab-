from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

driver = webdriver.Chrome()

driver.get("https://www.selenium.dev/selenium/web/formPage.html")

dropdown = driver.find_element(By.NAME, "selectomatic")
s = Select(dropdown)

s.select_by_visible_text("Four")
print("Selected:", s.first_selected_option.text)

s.select_by_index(1)
print("Selected:", s.first_selected_option.text)

s.select_by_value("two")
print("Selected:", s.first_selected_option.text)

driver.quit()