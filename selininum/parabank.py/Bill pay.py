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

# Click Bill Pay
wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Bill Pay"))).click()

# Enter Payee Name
wait.until(EC.visibility_of_element_located((By.NAME, "payee.name"))).send_keys("John")

# Enter Address
wait.until(EC.visibility_of_element_located((By.NAME, "payee.address.street"))).send_keys("123 Main Street")

# Enter City
wait.until(EC.visibility_of_element_located((By.NAME, "payee.address.city"))).send_keys("Chennai")

# Enter State
wait.until(EC.visibility_of_element_located((By.NAME, "payee.address.state"))).send_keys("Tamil Nadu")

# Enter Zip Code
wait.until(EC.visibility_of_element_located((By.NAME, "payee.address.zipCode"))).send_keys("600001")

# Enter Phone Number
wait.until(EC.visibility_of_element_located((By.NAME, "payee.phoneNumber"))).send_keys("9876543210")

# Enter Account Number
wait.until(EC.visibility_of_element_located((By.NAME, "payee.accountNumber"))).send_keys("123456")

# Enter Verify Account Number
wait.until(EC.visibility_of_element_located((By.NAME, "verifyAccount"))).send_keys("123456")

# Enter Amount
wait.until(EC.visibility_of_element_located((By.NAME, "amount"))).send_keys("100")

# Select From Account
from_account = wait.until(EC.presence_of_element_located((By.NAME, "fromAccountId")))
Select(from_account).select_by_visible_text("16341")

# Click SEND PAYMENT
wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@value='Send Payment']"))).click()