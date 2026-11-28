
from selenium.webdriver.common.by import By

class ParaBankLoginPage:
    __userName="//input[@name='username']"
    __password="//input[@name='password']"
    __loginBtn="//input[@class='button']"

    def __init__(self,driver):
        self.driver=driver

    def enter_userName(self,UserVal):
        self.driver.find_element(By.XPATH,self.__userName).send_keys(UserVal)

    def enter_password(self, PassVal):
        self.driver.find_element(By.XPATH, self.__password).send_keys(PassVal)

    def click_LoginBtn(self):
        self.driver.find_element(By.XPATH,self.__loginBtn).click()







