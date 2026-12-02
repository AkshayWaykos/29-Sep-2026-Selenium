import time
from selenium import webdriver
from Class1_LoginPage import OrangeLoginPage
from Class2_HomePageAction import HomePageAction
from Class3_BackToLoginScreen import BackToLoginPage

driver=webdriver.Firefox()
driver.get("https://opensource-demo.orangehrmlive.com/")
time.sleep(2)

#Class1 Obj Creation and Method calling
LoginPObj=OrangeLoginPage(driver)
LoginPObj.enter_username("Admin")
time.sleep(2)
LoginPObj.enter_password("admin123")
time.sleep(2)
LoginPObj.click_LoginBtn()

print("------Login Page class Pass Successfully-----")


#Class2 Obj Creation and Method calling

time.sleep(4)
HomeObj=HomePageAction(driver)
time.sleep(2)
HomeObj.click_profile()
time.sleep(2)
HomeObj.click_about()
time.sleep(2)
HomeObj.click_closePop()
time.sleep(2)
HomeObj.click_profileAgain()
time.sleep(2)
HomeObj.click_logoutBtn()
time.sleep(2)

print("-------=Home Page Action Pass Successfully---------")

BackPageObj=BackToLoginPage(driver)

actloginLogoText=BackPageObj.getLogo()
exploginLogoText="Login"

if actloginLogoText==exploginLogoText:
    print("Proper Logo text of Login Screen")
else:
    print("Mismatch of Login screen Logo Text.")

driver.close()



