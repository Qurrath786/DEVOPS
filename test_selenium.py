from selenium import webdriver
from selenium.webdriver.common.by import By
from pathlib import Path
import time

# Open Chrome
driver = webdriver.Chrome()

# Open HTML file from the same folder
file_path = Path(__file__).with_name("index.html").resolve().as_uri()
driver.get(file_path)

time.sleep(2)

# Test Case 1: Check heading
heading = driver.find_element(By.ID, "greeting")
assert heading.text == "Hello, World!"
print("Test Case 1: Page Loaded - PASS")

# Test Case 2: Check button
button = driver.find_element(By.ID, "changeText")
assert button is not None
print("Test Case 2: Button Exists - PASS")

# Test Case 3: Check initial heading
assert heading.text == "Hello, World!"
print("Test Case 3: Initial Heading - PASS")

# Test Case 4: Click button
button.click()
time.sleep(1)

heading = driver.find_element(By.ID, "greeting")
assert heading.text == "Hello, Selenium!"
print("Test Case 4: Button Click - PASS")

# Close Chrome
driver.quit()