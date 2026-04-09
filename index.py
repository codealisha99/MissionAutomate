from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

print("Browser started successfully!")
driver.implicitly_wait(10)
driver.get("https://www.google.com")
my_keys = driver.find_element("name", "q").send_keys("Selenium WebDriver")
progress_element = driver.find_element_by_class_name('progress-label')
print (f" {progress_element.text == 'Completed!'}")
WebDriverWait(driver, 38).until()

time.sleep(10)

webdriver_wait = WebDriverWait(driver, 10).until(
    EC.text_to_be_present_in_element()
)


