import time
from selenium import webdriver
from Class11_LoginClass import ParaBankLoginPage
from Class12_HomePage import ParaBankHomePage

driver=webdriver.Firefox()
driver.get("https://parabank.parasoft.com/parabank/openaccount.htm")

loginObj=ParaBankLoginPage(driver)
loginObj.enter_userName("john")
time.sleep(2)
loginObj.enter_password("demo")
time.sleep(2)
loginObj.click_LoginBtn()

print("ParaBankLoginPage has been executed")

print("--------------------------------")

homeObj=ParaBankHomePage(driver)
homeObj.click_NewAccOption()
time.sleep(2)
homeObj.select_AccTypeOption()
time.sleep(2)
homeObj.select_ExiAccNo()
time.sleep(2)
homeObj.click_AccOpenBtn()
time.sleep(2)
homeObj.getNewAccNo()
time.sleep(2)
homeObj.click_logout()
time.sleep(2)

print("ParaBankHomePage has been executed")

print("--------------------------------")

time.sleep(2)
driver.close()