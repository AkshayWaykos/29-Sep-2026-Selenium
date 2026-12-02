from selenium.webdriver.common.by import By

class HomePage:
    __Products           ="//span[text()='Products']"
    __allProdNames       ="//div[@class='inventory_item_name ']"
    __addToCardBackpack  ="(//button[contains(text(),'Add to cart')])[1]"
    __addToCardBikeLight ="(//button[contains(text(),'Add to cart')])[2]"
    __shoppingBucket     ="//a[@class='shopping_cart_link']"

    def __init__(self,driver):
        self.driver=driver

    def get_productText(self):
        pagetext=self.driver.find_element(By.XPATH,self.__Products).text
        print(pagetext)

    def get_allProdNames(self):
        allProductsNames=self.driver.find_elements(By.XPATH,self.__allProdNames)
        for eachproductsName in allProductsNames:
            print(eachproductsName.text)


    def click_addToCardBackpack(self):
        self.driver.find_element(By.XPATH,self.__addToCardBackpack).click()

    def click_addToCardBikeLight(self):
        self.driver.find_element(By.XPATH,self.__addToCardBikeLight).click()

    def click_shoppintBucket(self):
        self.driver.find_element(By.XPATH,self.__shoppingBucket).click()




