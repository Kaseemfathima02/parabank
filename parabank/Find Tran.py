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

# Click Find Transactions
wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Find Transactions"))).click()

# Select Account Number
account = wait.until(EC.presence_of_element_located((By.ID, "accountId")))
Select(account).select_by_visible_text("16341")


# Find by Transaction ID

transaction_id = wait.until(EC.visibility_of_element_located((By.ID, "transactionId")))
transaction_id.send_keys("12345")

wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'FIND TRANSACTIONS')]"))).click()


# Find by Date

date = wait.until(EC.visibility_of_element_located((By.ID, "transactionDate")))
date.send_keys("08-16-2026")

wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'FIND TRANSACTIONS')]"))).click()

# Find by Date Range

from_date = wait.until(
    EC.visibility_of_element_located((By.ID, "fromDate")))
from_date.send_keys("08-01-2026")

to_date = wait.until(EC.visibility_of_element_located((By.ID, "toDate")))
to_date.send_keys("08-16-2026")

wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'FIND TRANSACTIONS')]"))).click()

# Find by Amount
amount = wait.until(EC.visibility_of_element_located((By.ID, "amount")))
amount.send_keys("100")

wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'FIND TRANSACTIONS')]"))).click()