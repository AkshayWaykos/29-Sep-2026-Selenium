import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from BankLoginPage11 import LoginPage
from BankHomePage22 import BankHomePage

driver=webdriver.Firefox()
driver.get("https://parabank.parasoft.com/parabank/openaccount.htm")

LoginObj=LoginPage(driver)
LoginObj.enterUserName("john")
time.sleep(2)
LoginObj.enterPassword("demo")
time.sleep(2)
LoginObj.clickButton()

print("ParaBankLoginPage has been executed")

HomePageObj=BankHomePage(driver)
HomePageObj.click_AccType()
time.sleep(2)
HomePageObj.select_Acc()
time.sleep(2)
HomePageObj.select_existingAcc()
time.sleep(2)
HomePageObj.click_OpenAccBtn()
time.sleep(2)
HomePageObj.getNewAccNo()
time.sleep(2)
HomePageObj.click_logout()
time.sleep(2)


driver.close()

