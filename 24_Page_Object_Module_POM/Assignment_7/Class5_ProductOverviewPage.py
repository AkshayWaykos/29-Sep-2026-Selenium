
from selenium.webdriver.common.by import By

class OverviewPage:
    __OverViewText="//span[text()='Checkout: Overview']"
    __FinishBtn="//button[text()='Finish']"
    __orderPlaced="//h2[text()='Thank you for your order!']"
    __backToHome="//button[text()='Back Home']"
    __humburger="//button[@id='react-burger-menu-btn']"
    __logoutBtn="//a[contains(text(),'Logout')]"


    def __init__(self,driver):
        self.driver=driver

    def get_OverViewText(self):
        OverViewText=self.driver.find_element(By.XPATH,self.__OverViewText).text
        print(OverViewText)

    def click_finishBtn(self):
        self.driver.find_element(By.XPATH,self.__FinishBtn).click()

    def get_orderPlaceText(self):
        showText=self.driver.find_element(By.XPATH,self.__orderPlaced).text
        print(showText)

    def click_BackToProducts(self):
        self.driver.find_element(By.XPATH,self.__backToHome).click()

    def click_humburger(self):
        self.driver.find_element(By.XPATH,self.__humburger).click()

    def clikc_logoutBtn(self):
        self.driver.find_element(By.XPATH,self.__logoutBtn).click()

