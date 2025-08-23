import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

class ShopPage:
    def __init__(self, driver):
        self.driver = driver
        self.product_cards = (By.XPATH, '//div[@class="card h-100"]')

    def add_product_to_cart(self, product_name):
        products = self.driver.find_elements(*self.product_cards)
        for product in products:
            productName = product.find_element(By.XPATH, "div/h4/a").text
            if productName == product_name:
                product.find_element(By.XPATH, "div/button").click()


