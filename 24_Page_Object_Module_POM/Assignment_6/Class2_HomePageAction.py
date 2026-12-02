
from selenium.webdriver.common.by import By

class HomePageAction:
    __profile="//i[@class='oxd-icon bi-caret-down-fill oxd-userdropdown-icon']"
    __about="//a[contains(text(),'About')]"
    __closePopup="//button[@class='oxd-dialog-close-button oxd-dialog-close-button-position']"
    __profileAgain = "//i[@class='oxd-icon bi-caret-down-fill oxd-userdropdown-icon']"
    __logout="//a[contains(text(),'Logout')]"

    def __init__(self,driver):
        self.driver=driver

    def click_profile(self):
        self.driver.find_element(By.XPATH,self.__profile).click()

    def click_about(self):
        self.driver.find_element(By.XPATH,self.__about).click()

    def click_closePop(self):
        self.driver.find_element(By.XPATH,self.__closePopup).click()

    def click_profileAgain(self):
        self.driver.find_element(By.XPATH,self.__profile).click()

    def click_logoutBtn(self):
        self.driver.find_element(By.XPATH,self.__logout).click()




