# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.common.action_chains import ActionChains
# driver = webdriver.Chrome()
# driver.get("https://www.amazon.in")
# import time
# account = driver.find_element(By.ID, "nav-link-accountList")
#
# actions = ActionChains(driver)
# actions.move_to_element(account).perform()
# time.sleep(3)
# print("Mouse Hover Done")



from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
driver = webdriver.Chrome()
driver.get("https://demoqa.com/buttons")
import time
double_click_btn = driver.find_element(By.ID, "doubleClickBtn")

actions = ActionChains(driver)
button=actions.double_click(double_click_btn)
time.sleep(6)
button.perform()
print("Double Click Done")
# actions.click(element).perform()
# actions.double_click(element).perform()
# actions.context_click(element).perform()  # Right Click
# actions.drag_and_drop(source,target).perform()


