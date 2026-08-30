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
address.send_keys("Kodungaiyur")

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
ssn.send_keys("FFFSSS")

# Username
username = wait.until(EC.visibility_of_element_located((By.ID, "customer.username")))
username.send_keys("Sana456")

# Password
password = wait.until(EC.visibility_of_element_located((By.ID, "customer.password")))
password.send_keys("Sana@456")

# Confirm Password
confirm_password = wait.until(EC.visibility_of_element_located((By.ID, "repeatedPassword")))
confirm_password.send_keys("Sana@456")

# REGISTER

# Wait until Register button is clickable
register_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@value='Register']")))
register_button.click()
print("Registration completed successfully")

# LOGIN

# Wait for Username field
username = wait.until(EC.visibility_of_element_located((By.NAME, "username")))
username.send_keys("Sana456")


# Wait for Password field
password = wait.until(EC.visibility_of_element_located((By.NAME, "password")))
password.send_keys("Sana@456")


# Wait for Login button and click
login_button = wait.until(EC.element_to_be_clickable((By.XPATH, "(//*[@class='button'])[2]")))
login_button.click()

print("Login button clicked successfully")