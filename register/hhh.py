from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
driver = webdriver.Chrome()
driver.get("https://parabank.parasoft.com/parabank/index.htm")
driver.maximize_window()
wait = WebDriverWait(driver, 10)
driver.delete_all_cookies()
time.sleep(5)


driver.find_element(By.XPATH,"(//*[contains(text(),'Register')])[2]").click()
driver.find_element(By.NAME,'customer.firstName').send_keys("kaseem")
driver.find_element(By.ID,'customer.lastName').send_keys("Fathima")
driver.find_element(By.ID,'customer.address.street').send_keys("Kodungaiyur")
# driver.find_element(By.XPATH,"(//*[@class='input'])[6]").send_keys("Chennai")
driver.find_element(By.ID,'customer.address.city').send_keys("Chennai")
driver.find_element(By.ID,'customer.address.state').send_keys("Tamil Nadu")
driver.find_element(By.NAME,'customer.address.zipCode').send_keys("600118")
# driver.find_element(By.XPATH,"(//*[@class='input'])[9]").send_keys("9876543210")
driver.find_element(By.ID,'customer.phoneNumber').send_keys("9876543210")
driver.find_element(By.NAME,'customer.ssn').send_keys("FFFSSS")

# driver.find_element(By.XPATH,"(//*[@class='input'])[11]").send_keys("Kaseem Fathima")
driver.find_element(By.ID,'customer.username').send_keys("Admin54321")
# driver.find_element(By.XPATH,"(//*[@class='input'])[12]").send_keys("admin@12345")
driver.find_element(By.NAME,'customer.password').send_keys("AD123")
# driver.find_element(By.XPATH,"(//*[@class='input'])[13]").send_keys("admin@12345")
driver.find_element(By.ID,'repeatedPassword').send_keys("AD123")
driver.find_element(By.XPATH,"(//*[@class='button'])[3]").click()
time.sleep(10)


# customer login
driver.find_element(By.NAME,'username').send_keys("Admin54321")
driver.find_element(By.NAME,'password').send_keys("AD123")
driver.find_element(By.XPATH,"(//*[@class='button'])[2]").click()
time.sleep(3)

driver.find_element(By.XPATH,"(//*[contains(text(),'About Us')])[2]").click()
time.sleep(5)

driver.find_element(By.XPATH,"(//*[contains(text(),'Products')])[1]").click()
time.sleep(5)
