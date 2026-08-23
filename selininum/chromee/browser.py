#import webbrowser

#webbrowser.open("https://in.search.yahoo.com/search?fr=mcafee&type=E210IN105G0&p=yahoo")
#webbrowser.open_new_tab("https://www.bing.com/search?filters=ufn%3a%22Facebook%22+sid%3a%224bc8f781-7083-d1a0-f781-9466e0eb62e7%22&asbe=AS&qs=MB&pq=face&sk=CSYN1UAS8LC2LS5AS6&sc=25-4&pglt=419&q=facebook&cvid=3dd7688f2243454e85aa536d1856827b&gs_lcrp=EgRlZGdlKgcIABAuGPkHMgcIABAuGPkHMgYIARBFGDkyBggCEAAYQDIGCAMQABhAMgYIBBAuGEAyBggFEAAYQDIGCAYQABhAMgYIBxAAGEAyBggIEAUYQNIBCDQyNzVqMGo3qAIIsAIB&FORM=ANSPA1&PC=SCOODB&source=chrome.ob")
#webbrowser.open_new("https://www.bing.com/search?qs=AS&pq=chr&sk=CSYN1UAS8AS12LS1&sc=25-3&pglt=419&q=chrome&cvid=68211b87d5ff4356abe70448eba96eed&gs_lcrp=EgRlZGdlKgYIARAAGEAyBggAEEUYOTIGCAEQABhAMgYIAhAuGEAyBggDEAAYQDIGCAQQABhAMgYIBRAAGEAyBggGEC4YQDIGCAcQLhhAMgYICBAAGEDSAQg2MjQyajBqN6gCCLACAQ&FORM=ANNTA1&PC=SCOODB&source=chrome.ob")


# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from webdriver_manager.chrome import ChromeDriverManager
# from selenium.webdriver.common.by import By
# import time
# driver= webdriver.Chrome(service=Service(ChromeDriverManager().install()))
# driver.get("https://www.google.com/")
# driver.find_element(By.CLASS_NAME,"gLFyf").send_keys("Laptop")
# driver.find_element(By.NAME,"q").click()
# time.sleep(5)
# driver.find_element(By.XPATH,"//*[@class='gLFyf']").send_keys("Monitor")
# driver.find_element(By.LINK_TEXT,'Images').click()
# driver.find_element(By.PARTIAL_LINK_TEXT,'ima').click()
# driver.quit()




from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
import time
# driver=webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver = webdriver.Chrome()
driver.get("https://www.tutorialspoint.com/selenium/practice/selenium_automation_practice.php")
time.sleep(7)
driver.find_element(By.ID,'name').send_keys("Fathima")
time.sleep(7)
driver.find_element(By.NAME,'email').send_keys("Fathima1234@gmail.com")
time.sleep(7)
driver.find_element(By.XPATH, "(//*[@type='radio'])[2]").click()
time.sleep(8)
driver.find_element(By.NAME,'mobile').send_keys("123456789")
time.sleep(9)
driver.find_element(By.ID,'dob').send_keys("05/15/2002")
time.sleep(8)
driver.find_element(By.ID,'subjects').send_keys("English")
time.sleep(7)
driver.find_element(By.XPATH, "(//*[@type='checkbox'])[2]").click()
time.sleep(7)
driver.find_element(By.XPATH,"(//*[@type='checkbox'])[3]").click()
time.sleep(8)
driver.find_element(By.XPATH, "(//*[@id='picture'])").send_keys("C://Users//kasee//OneDrive//Desktop//Hi.txt")
time.sleep(7)
driver.find_element(By.XPATH,"//label[@class='clol-form-label'][1]").click()
time.sleep(6)
driver.find_element(By.XPATH,'//textarea[@id="picture"]').send_keys("Chennai")
time.sleep(8)
# locate the dropdown
from selenium.webdriver.support.ui import Select
dropdown=Select(driver.find_element(By.ID,'state'))
time.sleep(8)
dropdown.select_by_visible_text("Uttar Pradesh")
time.sleep(7)
dropdown=Select(driver.find_element(By.ID,'city'))
time.sleep(8)
dropdown.select_by_visible_text("Meerut")
time.sleep(8)
driver.find_element(By.XPATH,"//*[@type='submit']").click()
time.sleep(8)

driver.quit()

# #import webbrowser
# #webbrowser.open('http://www.google.com')


