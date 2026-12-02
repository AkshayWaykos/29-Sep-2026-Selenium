from selenium import webdriver
from selenium.webdriver.common.by import By

class LoginPage:
    __username="//input[@id='user-name']"
    __password="//input[@id='password']"
    __loginBtn="//input[@id='login-button']"

    def __init__(self,driver):
        self.driver=driver

    def enter_userName(self,UserNameVal):
        self.driver.find_element(By.XPATH,self.__username).send_keys(UserNameVal)

    def enter_password(self,PasswordVal):
        self.driver.find_element(By.XPATH,self.__password).send_keys(PasswordVal)

    def click_loginBtn(self):
        self.driver.find_element(By.XPATH,self.__loginBtn).click()
