from selenium.webdriver.common.by import By

class BankHomePage:
    __OpenaccountType="//a[@href='openaccount.htm']"
    __selectAcc="//option[@value='1']"
    __existingAcc="//option[@value='13344']"
    __OpenAccBtn="//input[@value='Open New Account']"
    __newAccNo = "/html/body/div[1]/div[3]/div[2]/div/div[2]/p[2]"
    __logoutBtn = "//a[contains(text(),'Log Out')]"

    def __init__(self,driver):
        self.driver=driver

    def click_AccType(self):
        self.driver.find_element(By.XPATH,self.__OpenaccountType).click()

    def select_Acc(self):
        self.driver.find_element(By.XPATH,self.__selectAcc).click()

    def select_existingAcc(self):
        self.driver.find_element(By.XPATH,self.__existingAcc).click()

    def click_OpenAccBtn(self):
        self.driver.find_element(By.XPATH,self.__OpenAccBtn).click()

    def getNewAccNo(self):
        accNo=self.driver.find_element(By.XPATH,self.__newAccNo).text
        print(accNo)

    def click_logout(self):
        self.driver.find_element(By.XPATH,self.__logoutBtn).click()








