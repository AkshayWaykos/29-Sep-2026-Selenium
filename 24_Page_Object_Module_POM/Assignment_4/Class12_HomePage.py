
from selenium.webdriver.common.by import By

class ParaBankHomePage:
    __OpenNewAcc="//a[@href='openaccount.htm']"
    __AccType="//option[contains(text(),'SAVINGS')]"
    __ExiAcc="//option[contains(text(),'13011')]"
    __button="//input[@class='button']"
    __newAccNo="/html/body/div[1]/div[3]/div[2]/div/div[2]/p[2]"
    __logoutBtn="//a[contains(text(),'Log Out')]"

    def __init__(self,driver):
        self.driver=driver

    def click_NewAccOption(self):
        self.driver.find_element(By.XPATH,self.__OpenNewAcc).click()

    def select_AccTypeOption(self):
        self.driver.find_element(By.XPATH,self.__AccType).click()

    def select_ExiAccNo(self):
        self.driver.find_element(By.XPATH,self.__ExiAcc).click()

    def click_AccOpenBtn(self):
        self.driver.find_element(By.XPATH,self.__button).click()

    def getNewAccNo(self):
        accNo=self.driver.find_element(By.XPATH,self.__newAccNo).text
        print(accNo)

    def click_logout(self):
        self.driver.find_element(By.XPATH,self.__logoutBtn).click()

