import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains

class Mouse_DragAndDrop:
    driver=webdriver.Firefox()
    driver.get("https://demo.guru99.com/test/drag_drop.html")

    time.sleep(4)
    sourAmount=driver.find_element(By.XPATH,"(//a[@class='button button-orange'])[3]")
    destPlace=driver.find_element(By.XPATH,"(//li[@class='placeholder'])[2]")

    action=ActionChains(driver)
    # approach 2
    action.move_to_element(sourAmount).click_and_hold().move_to_element(destPlace).release().perform()

    time.sleep(5)
    sourBank=driver.find_element(By.XPATH,"//a[contains(text(),'BANK')]")
    descAcco=driver.find_element(By.XPATH,"(//li[@class='placeholder'])[1]")

    #approach 2
    action.drag_and_drop(sourBank,descAcco).perform()

    time.sleep(4)
    driver.close()