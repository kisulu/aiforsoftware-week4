## Sample Selenium Python Script:

from selenium import webdriver
from selenium.webdriver.common.by import By
import time
 
driver = webdriver.Chrome()
driver.get("https://practicetestautomation.com/practice-test-login/")

driver.find_element(By.ID, "username").send_keys("student")

driver.find_element(By.ID, "password").send_keys("Password123")
driver.find_element(By.ID, "submit").click()

## Capture result
if "logged-in-successfully" in driver.current_url:
    print("✅ Valid login test passed.")
else:
    print("❌ Valid login test failed.")

driver.quit()
