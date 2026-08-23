from selenium import webdriver
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
driver = webdriver.Chrome()
driver.get("https://parabank.parasoft.com/parabank/register.htm;jsessionid=F814C088102F63997BB091F1326184F2")
driver.maximize_window()
wait = WebDriverWait(driver, 10)
driver.delete_all_cookies()
time.sleep(5)

# register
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

# Open New Account
driver.find_element(By.XPATH,"(//*[contains(text(),'Open New Account')])[1]").click()
from selenium.webdriver.support.ui import Select
Account = Select(driver.find_element(By.XPATH,"//*[@class='input'][1]"))
Account.select_by_visible_text("SAVINGS")
Funds = Select(driver.find_element(By.ID,'fromAccountId'))
Funds.select_by_value("13677")
driver.find_element(By.XPATH,"(//*[@class='button'])[2]").click()
time.sleep(6)

# Account Overview
driver.find_element(By.XPATH,"(//*[contains(text(),'Accounts Overview')])[2]").click()
driver.find_element(By.XPATH,"//*[contains(text(),13344)]").click()
Period = Select(driver.find_element(By.ID,'month'))
Period.select_by_visible_text("November")
Type = Select(driver.find_element(By.ID,'transactionType'))
Type.select_by_visible_text("Debit")
driver.find_element(By.XPATH,"(//*[@class='button'])[2]").click()
time.sleep(7)

# Transfer Funds
driver.find_element(By.XPATH,"(//*[contains(text(),'Transfer Funds')])[2]").click()
driver.find_element(By.ID,'amount').send_keys("5000")
AccNo = Select(driver.find_element(By.ID,'fromAccountId'))
AccNo.select_by_value("17673")
ToAcc = Select(driver.find_element(By.ID,'toAccountId'))
ToAcc.select_by_value("17673")
driver.find_element(By.XPATH,"(//*[@class='button'])[2]").click()
time.sleep(7)








