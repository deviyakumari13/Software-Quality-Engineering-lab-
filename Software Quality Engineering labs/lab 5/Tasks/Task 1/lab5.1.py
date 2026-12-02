from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()

driver.get("https://demoqa.com/dynamic-properties")

wait = WebDriverWait(driver, 15)

start = time.time()

btn1 = wait.until(
    EC.element_to_be_clickable((By.ID, "enableAfter"))
)

end = time.time()

btn1.click()
print("Enable After button clicked")

btn2 = wait.until(
    EC.element_to_be_clickable((By.ID, "visibleAfter"))
)
btn2.click()
print("Visible After button clicked")

btn3 = wait.until(
    EC.visibility_of_element_located((By.ID, "colorChange"))
)
print("Color Change element:", btn3.text)

print("Explicit Wait Time:", round(end - start, 2), "seconds")

driver.quit()
