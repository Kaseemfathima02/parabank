from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

# Launch Chrome
driver = webdriver.Chrome()

# Open ParaBank
driver.get("https://parabank.parasoft.com/parabank/index.htm")

# Maximize browser

driver.maximize_window()

# Create explicit wait
wait = WebDriverWait(driver, 10)

# Click Open New Account
open_account = wait.until(EC.element_to_be_clickable((By.XPATH,"(//*[contains(text(),'Open New Account')][1])"))).click()

# Click Open New Account
wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Open New Account"))).click()

# Select Account Type - CHECKING
account_type = wait.until(EC.presence_of_element_located((By.XPATH,"//*[@id='type']")))
Select(account_type).select_by_visible_text("CHECKING")

# Select Account Type - Saving
#account_type = wait.until(EC.presence_of_element_located((By.ID, "type")))
#Select(account_type).select_by_visible_text("SAVING")

# Select Existing Account - 16341
existing_account = wait.until(EC.presence_of_element_located((By.XPATH,"//*[@class='input'][2]")))
Select(existing_account).select_by_visible_text("16341")

# Click OPEN NEW ACCOUNT
wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@value='Open New Account']"))).click()

# Click Accounts Overview
wait.until(EC.element_to_be_clickable((By.XPATH, "//a[text()='Accounts Overview']"))).click()