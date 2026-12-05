import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


driver=webdriver.Firefox()
driver.get("https://www.youtube.com/")

time.sleep(5)
driver.save_screenshot("C:\\Users\\Admin\\PycharmProjects\\29-Sep-2026-Selenium\\6_ScreenShoot\\ScreenShoot\\TodaySS1.png")

time.sleep(4)
driver.find_element(By.XPATH,"//input[@name='search_query']").send_keys("CASA song")
time.sleep(4)
driver.find_element(By.XPATH,"//button[@title='Search']").click()
time.sleep(4)
driver.find_element(By.XPATH,'//yt-formatted-string[contains(text(),"Casa Tupka Anthemo | @YoYoHoneySingh  feat. Priyanshi | Full Video")]').click()
time.sleep(5)
driver.save_screenshot("C:\\Users\\Admin\\PycharmProjects\\29-Sep-2026-Selenium\\6_ScreenShoot\\ScreenShoot\\TodaySS2.png")
time.sleep(4)
