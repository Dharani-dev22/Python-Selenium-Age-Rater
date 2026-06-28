import os
import time
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Firefox()

try:
    current_folder = Path(os.getcwd())
    html_file = current_folder / "form.html"
    
    driver.get(html_file.as_uri())
    
    time.sleep(2)
    
    input_box = driver.find_element(By.ID, "storyInput")
    input_box.send_keys("Once upon a time, a small cat ran fast.")
    
    time.sleep(1)
    
    button = driver.find_element(By.ID, "analyzeBtn")
    button.click()
    
    time.sleep(2)
    
    result_display = driver.find_element(By.ID, "ratingResult")
    print("UI Output: " + result_display.text)

finally:
    driver.quit()