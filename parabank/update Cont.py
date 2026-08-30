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