from selenium.webdriver.common.by import By

class YourDetails:
    __firstName="//input[@id='first-name']"
    __lastName="//input[@id='last-name']"
    __postalCode="//input[@id='postal-code']"
    __continueBtn="//input[@id='continue']"

    def __init__(self,driver):
        self.driver=driver

    def enter_FName(self,FNameVal):
        self.driver.find_element(By.XPATH,self.__firstName).send_keys(FNameVal)

    def enter_LName(self,LNameVal):
        self.driver.find_element(By.XPATH,self.__lastName).send_keys(LNameVal)

    def enter_postalCode(self,PCodeVal):
        self.driver.find_element(By.XPATH,self.__postalCode).send_keys(PCodeVal)

    def click_continueBtn(self):
        self.driver.find_element(By.XPATH,self.__continueBtn).click()

    