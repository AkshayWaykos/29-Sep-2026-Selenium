from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from Class1_LoginPage import LoginPage
from Class2_HomePage import HomePage
from Class3_YourCart import YourCartPage
from Class4_YourInformation import YourDetails
from Class5_ProductOverviewPage import OverviewPage

class SwagApplicationE2E:
    driver=webdriver.Firefox()
    driver.get("https://www.saucedemo.com/")
    time.sleep(4)

    loginObj=LoginPage(driver)
    loginObj.enter_userName("standard_user")
    loginObj.enter_password("secret_sauce")
    loginObj.click_loginBtn()

    print("----LoginPage Class Executed----------")

    HomeObj=HomePage(driver)
    HomeObj.get_productText()
    HomeObj.get_allProdNames()
    HomeObj.click_addToCardBackpack()
    HomeObj.click_addToCardBikeLight()
    HomeObj.click_shoppintBucket()

    print("----HomePage Class Executed----------")

    YCTObj=YourCartPage(driver)
    YCTObj.get_YourCartText()
    YCTObj.click_checkoutBtn()

    print("----YourCart Class Executed----------")

    DetailsObj=YourDetails(driver)
    DetailsObj.enter_FName("abcd")
    DetailsObj.enter_LName("wxyz")
    DetailsObj.enter_postalCode("500071")
    DetailsObj.click_continueBtn()

    print("----YourDetails Class Executed----------")

    OverVPObj=OverviewPage(driver)
    OverVPObj.get_OverViewText()
    OverVPObj.click_finishBtn()
    OverVPObj.get_orderPlaceText()
    time.sleep(5)
    OverVPObj.click_BackToProducts()
    time.sleep(5)
    OverVPObj.click_humburger()
    time.sleep(5)
    OverVPObj.clikc_logoutBtn()

    print("----OverviewPage Class Executed----------")

    time.sleep(5)
    driver.close()








