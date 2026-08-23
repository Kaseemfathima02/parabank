import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
driver = webdriver.Chrome()
driver.get("https://www.tutorialspoint.com/selenium/practice/alerts.php")
driver.maximize_window()
wait = WebDriverWait(driver,20)
driver.find_element(By.XPATH,"//button[text()='Alert']").click()
A=wait.until(EC.alert_is_present())
print("Alert Text:",A.text)
# Print(A.text)
time.sleep(2)
A.accept()

# Conform box

driver.find_element(By.XPATH,"(//button[@class='btn btn-primary'])[3]").click()
C=wait.until(EC.alert_is_present())
print("Confirm Alert Text:",C.text)
time.sleep(2)
#C.accept()
C.dismiss()

# prompt box
driver.find_element(By.XPATH,"(//button[@class='btn btn-primary'])[4]").click()
P=wait.until(EC.alert_is_present())
P.send_keys("Fathima")
print("Prompt Alert Text:",P.text)
time.sleep(5)
P.accept()

driver.quit()



