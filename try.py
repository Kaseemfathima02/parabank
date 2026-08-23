# from selenium import webdriver
# from selenium.webdriver.common.by import By
# # from selenium.webdriver.common.keys import Keys
# from selenium.webdriver.support.wait import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
#
# driver = webdriver.Chrome()
# driver.get("https://www.google.com")
# driver.maximize_window()

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

# Open browser
driver = webdriver.Chrome()
driver.get("https://www.tutorialspoint.com/selenium/practice/selenium_automation_practice.php")

# Create wait object
wait = WebDriverWait(driver, 50)

# Name
wait.until(EC.presence_of_element_located((By.ID, "name"))).send_keys("Fathima")
wait.until(EC.

# Email
driver.find_element(By.NAME, "email").send_keys("fathima@gmail.com")

# Gender
driver.find_elements(By.XPATH, "//*[@type='radio']")[1].click()

# Mobile
driver.find_element(By.ID, "mobile").send_keys("9876543210")

# DOB
driver.find_element(By.ID, "dob").send_keys("15/05/2002")

# Subject
driver.find_element(By.ID, "subjects").send_keys("English")

# Hobbies
driver.find_elements(By.XPATH, "//*[@type='checkbox']")[1].click()
driver.find_elements(By.XPATH, "//*[@type='checkbox']")[2].click()

# Upload file
driver.find_element(By.ID, "picture").send_keys(
    r"C:\Users\kasee\OneDrive\Desktop\Hi.txt"
)

# Address
driver.find_element(By.NAME, "picture").send_keys("Chennai")

# State dropdown
Select(driver.find_element(By.ID, "state")) \
    .select_by_visible_text("Uttar Pradesh")

# City dropdown
Select(driver.find_element(By.ID, "city")) \
    .select_by_visible_text("Meerut")

# Submit
driver.find_element(By.XPATH, "//*[@type='submit']").click()

driver.quit()
