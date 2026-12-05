import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

driver=webdriver.Firefox()
driver.get("https://www.amazon.in/")
time.sleep(4)

SingIn=driver.find_element(By.XPATH,"//span[text()='Hello, sign in']")

action=ActionChains(driver)

action.move_to_element(SingIn).perform()

time.sleep(5)
driver.find_element(By.XPATH,"//span[text()='Your Wish List']")

time.sleep(5)
driver.close()