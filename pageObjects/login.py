from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select



class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.username_input = (By.ID, "username")
        self.password = (By.ID,"password")
        self.dropdown = (By.XPATH, '//select[@class="form-control"]')
        self.check_box_terms = (By.ID, "terms")
        self.sign_button = (By.ID,"signInBtn")

    def login(self):
        self.driver.find_element(*self.username_input).send_keys("rahulshettyacademy")
        self.driver.find_element(*self.password).send_keys("learning")

        dropdown_element = self.driver.find_element(*self.dropdown)
        dropdown = Select(dropdown_element)
        dropdown.select_by_value("teach")

        self.driver.find_element(*self.check_box_terms).click()
        self.driver.find_element(*self.sign_button).click()






























