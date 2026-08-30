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

# Click Transfer Funds
wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Transfer Funds"))).click()

# Enter transfer amount
amount = wait.until(EC.visibility_of_element_located((By.ID, "amount")))
amount.send_keys("100")

# Select From Account
from_account = wait.until(EC.presence_of_element_located((By.ID, "fromAccountId")))
Select(from_account).select_by_visible_text("16341")

# Select To Account
to_account = wait.until(EC.presence_of_element_located((By.ID, "toAccountId")))
Select(to_account).select_by_visible_text("17229")

# Click Transfer button
wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@value='Transfer']"))).click()
