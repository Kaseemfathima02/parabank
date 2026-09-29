from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(options=options)

driver.get("https://www.payplus.today/pricing")

wait = WebDriverWait(driver, 20)

button = wait.until(
    EC.element_to_be_clickable(
        (
            By.XPATH,
            "//button[contains(@class, 'pp-cta') and normalize-space()='Get Started']"
        )
    )
)

driver.execute_script(
    "arguments[0].scrollIntoView({block: 'center'});",
    button
)

button.click()

driver.quit()