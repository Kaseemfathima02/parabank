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

# Click Request Loan
wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Request Loan"))).click()

# Enter Loan Amount
loan_amount = wait.until(EC.visibility_of_element_located((By.NAME, "amount")))
loan_amount.send_keys("1000")

# Enter Down Payment
down_payment = wait.until(EC.visibility_of_element_located((By.NAME, "downPayment")))
down_payment.send_keys("100")

# Select From Account
account = wait.until(EC.presence_of_element_located((By.NAME, "fromAccountId")))
Select(account).select_by_visible_text("16341")

# Click APPLY NOW
wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@value='Apply Now']"))).click()


#Click Log Out
wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Log Out"))).click()
