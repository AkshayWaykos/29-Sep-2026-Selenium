from selenium.webdriver.common.by import By

class YourCartPage:
    __YourCartText="//span[text()='Your Cart']"
    __checkoutBtn="//button[@id='checkout']"


    def __init__(self,driver):
        self.driver=driver

    def get_YourCartText(self):
        cartPageText=self.driver.find_element(By.XPATH,self.__YourCartText).text
        return cartPageText

    def click_checkoutBtn(self):
        self.driver.find_element(By.XPATH,self.__checkoutBtn).click()

    