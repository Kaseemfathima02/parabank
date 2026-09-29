from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select

driver = webdriver.Chrome()
driver.get("https://product.payplus.today/Schedule")
driver.maximize_window()
wait = WebDriverWait(driver, 10)
sm = wait.until(EC.element_to_be_clickable((By.XPATH,"//*[@id='simple-tab-1']")))
sm.click()
wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "ADD NEW"))).click()
wait.until(EC.element_to_be_clickable((By.XPATH, "//input[@type='text']"))).send_keys("genderal shift")

Branch = wait.until(EC.presence_of_element_located((By.XPATH,"//*[@fdprocessedid='6r10b4']")))
Select(Branch).select_by_visible_text("Select branch")

