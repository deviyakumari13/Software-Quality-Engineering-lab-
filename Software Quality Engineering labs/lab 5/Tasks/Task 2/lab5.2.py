from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()

try:
    driver.implicitly_wait(10)
    driver.get("https://demoqa.com/dynamic-properties")

    start = time.time()
    btn = driver.find_element(By.ID, "visibleAfter")
    print("Implicit Wait:", time.time() - start)

    driver.quit()

    driver = webdriver.Chrome()
    driver.get("https://demoqa.com/dynamic-properties")

    start = time.time()
    wait = WebDriverWait(driver, 10)
    btn = wait.until(
        EC.visibility_of_element_located((By.ID, "visibleAfter"))
    )
    print("Explicit Wait:", time.time() - start)

finally:
    driver.quit()