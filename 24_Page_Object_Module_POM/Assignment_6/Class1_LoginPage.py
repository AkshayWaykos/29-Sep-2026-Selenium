from selenium.webdriver.common.by import By


class OrangeLoginPage:
    __UserName="//input[@placeholder='Username']"
    __PassWord="//input[@placeholder='Password']"
    __LoginBtn="//button[@type='submit']"

    def __init__(self,driver):
        self.driver=driver

    def enter_username(self,UserNameVal):
        self.driver.find_element(By.XPATH,self.__UserName).send_keys(UserNameVal)

    def enter_password(self,PasswVal):
        self.driver.find_element(By.XPATH,self.__PassWord).send_keys(PasswVal)

    def click_LoginBtn(self):
        self.driver.find_element(By.XPATH,self.__LoginBtn).click()

