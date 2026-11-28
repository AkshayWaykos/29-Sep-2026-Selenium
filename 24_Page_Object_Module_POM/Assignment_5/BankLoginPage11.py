
from selenium import webdriver
from selenium.webdriver.common.by import By

class LoginPage:
    __userName="//input[@name='username']"
    __passWord="//input[@name='password']"
    __LoginBtn="//input[@type='submit']"

    def __init__(self,driver):
        self.driver=driver

    def enterUserName(self,UserVal):
        self.driver.find_element(By.XPATH,self.__userName).send_keys(UserVal)

    def enterPassword(self,passwVal):
        self.driver.find_element(By.XPATH,self.__passWord).send_keys(passwVal)

    def clickButton(self):
        self.driver.find_element(By.XPATH,self.__LoginBtn).click()


