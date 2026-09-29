import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
driver = webdriver.Chrome()
driver.maximize_window()
time.sleep(10)
driver.get("https://www.payplus.today/pricing")
wait = WebDriverWait(driver, 10)
Button = wait.until(EC.element_to_be_clickable((By.XPATH,"(//button[@class='pp-cta'])[2]")))
Button.click()
#time.sleep(20)
driver.quit()
#Getbutton = wait.until(EC.element_to_be_clickable((By.XPATH,"(//*[@class='cp-checkout-btn btn-primary'])")))
#Getbutton.click()