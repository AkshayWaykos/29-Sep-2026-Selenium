from selenium.webdriver.common.by import By

class BackToLoginPage:
    __logo="//h5[@class='oxd-text oxd-text--h5 orangehrm-login-title']"

    def __init__(self,driver):
        self.driver=driver

    def getLogo(self):
        actloginLogoText=self.driver.find_element(By.XPATH,self.__logo).text
        return actloginLogoText

