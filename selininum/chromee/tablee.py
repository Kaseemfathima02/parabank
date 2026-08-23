from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
driver = webdriver.Chrome()
driver.maximize_window()

wait = WebDriverWait(driver, 10)

# ---------------------------
# Open Web Tables Page
# ---------------------------
driver.get("https://www.tutorialspoint.com/selenium/practice/webtables.php")
table = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "table")
    ))
# ---------------------------
# Read column headers
# ---------------------------
headers = table.find_elements(By.TAG_NAME, "th")

print("\nTABLE HEADERS")
print("-" * 50)

for header in headers:
    print(header.text)

# ---------------------------
# Read all table rows
# ---------------------------
rows = table.find_elements(By.CSS_SELECTOR, "tbody tr")

print("\nTABLE DATA")
print("-" * 50)

for row_number, row in enumerate(rows, start=1):
    cells = row.find_elements(By.TAG_NAME, "td")

    print(f"\nRow {row_number}")

    for cell_number, cell in enumerate(cells, start=1):
        print(f"  Column {cell_number}: {cell.text}")


# driver.quit()