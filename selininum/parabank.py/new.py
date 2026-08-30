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

# Wait until Register link is clickable and then click
register = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Register")))
register.click()

# Wait until Registration page is loaded
wait.until(EC.visibility_of_element_located((By.XPATH, "(//*[contains(text(),'Register')])[2]")))
print("Registration page opened successfully")
# REGISTRATION PAGE

# First Name
first_name = wait.until(EC.visibility_of_element_located((By.ID, "customer.firstName")))
first_name.send_keys("Kaseem")

# Last Name
last_name = wait.until(EC.visibility_of_element_located((By.ID, "customer.lastName")))
last_name.send_keys("Fathima")

# Address
address = wait.until(EC.visibility_of_element_located((By.ID, "customer.address.street")))
address.send_keys("123 Main Street")

# City
city = wait.until(EC.visibility_of_element_located((By.ID, "customer.address.city")))
city.send_keys("Chennai")

# State
state = wait.until(EC.visibility_of_element_located((By.ID, "customer.address.state")))
state.send_keys("Tamil Nadu")

# Zip Code
zipcode = wait.until(EC.visibility_of_element_located((By.ID, "customer.address.zipCode")))
zipcode.send_keys("600001")

# Phone Number
phone = wait.until(EC.visibility_of_element_located((By.ID, "customer.phoneNumber")))
phone.send_keys("9876543210")

# SSN
ssn = wait.until(EC.visibility_of_element_located((By.ID, "customer.ssn")))
ssn.send_keys("123456789")

# Username
username = wait.until(EC.visibility_of_element_located((By.ID, "customer.username")))
username.send_keys("Bot123456789")

# Password
password = wait.until(EC.visibility_of_element_located((By.ID, "customer.password")))
password.send_keys("Bot@12345")

# Confirm Password
confirm_password = wait.until(EC.visibility_of_element_located((By.ID, "repeatedPassword")))
confirm_password.send_keys("Bot@12345")

# REGISTER

# Wait until Register button is clickable
register_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@value='Register']")))
register_button.click()
print("Registration completed successfully")

# LOGIN

# Wait for Username field
username = wait.until(EC.visibility_of_element_located((By.NAME, "username")))
username.send_keys("Bot123456789")


# Wait for Password field
password = wait.until(EC.visibility_of_element_located((By.NAME, "password")))
password.send_keys("Bot@12345")


# Wait for Login button and click
login_button = wait.until(EC.element_to_be_clickable((By.XPATH, "(//*[@class='button'])[2]")))
login_button.click()

print("Login button clicked successfully")

# Click Open New Account
open_account = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[text()='Open New Account']"))).click()

# Click Open New Account
wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Open New Account"))).click()

# Select Account Type - CHECKING
account_type = wait.until(EC.presence_of_element_located((By.ID, "type")))
Select(account_type).select_by_visible_text("CHECKING")

# Select Existing Account - 16341
existing_account = wait.until(EC.presence_of_element_located((By.ID, "fromAccountId")))
Select(existing_account).select_by_visible_text("16341")

# Click OPEN NEW ACCOUNT
wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@value='Open New Account']"))).click()

# Click Accounts Overview
wait.until(EC.element_to_be_clickable((By.XPATH, "//a[text()='Accounts Overview']"))).click()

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

# Click Update Contact Info
wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Update Contact Info"))).click()

# Enter First Name
first_name = wait.until(EC.visibility_of_element_located((By.NAME, "customer.firstName")))
first_name.clear()
first_name.send_keys("Kaseem")

#  Enter Last Name
last_name = wait.until(EC.visibility_of_element_located((By.NAME, "customer.lastName")))
last_name.clear()
last_name.send_keys("Fathima")

# Enter Address
address = wait.until(EC.visibility_of_element_located((By.NAME, "customer.address.street")))
address.clear()
address.send_keys("Kodungaiyur")

# Enter City
city = wait.until(EC.visibility_of_element_located((By.NAME, "customer.address.city")))
city.clear()
city.send_keys("Chennai")

# Enter State
state = wait.until(EC.visibility_of_element_located((By.NAME, "customer.address.state")))
state.clear()
state.send_keys("Tamil Nadu")

# Enter Zip Code
zip_code = wait.until(EC.visibility_of_element_located((By.NAME, "customer.address.zipCode")))
zip_code.clear()
zip_code.send_keys("600118")

# Enter Phone Number
phone = wait.until(EC.visibility_of_element_located((By.NAME, "customer.phoneNumber")))
phone.clear()
phone.send_keys("9876543210")

#  Click UPDATE PROFILE
wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@value='Update Profile']"))).click()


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

