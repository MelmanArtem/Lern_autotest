import time
import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from base.base_class import Base
from utilities.logger import Logger


class CartPage(Base):

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    #Locators - локаторы элементов, которые находятся на странице корзины
    checkout_button = "//button[@id='checkout']"

    #Getters - методы, которые будут осуществлять поиск элементов, по локаторам, используя определенные условия поиска, и возвращающие результат данного поиска.
    def get_checkout_button(self):
        return WebDriverWait(self.driver, 10).until(expected_conditions.element_to_be_clickable((By.XPATH, self.checkout_button)))

    #Actions - методы, которые будут принимать результат поиска от Getters и производить требуемой действие, например кликать или вводить требуемую информацию.
    def click_checkout_button(self):
        self.get_checkout_button().click()
        print("Клик по кнопке Сheckout")

    #Methods - метод, содержащий список Actions, представленных в виде действий, например один метод может включать в себя несколько действий
    def product_confirmation(self):
        with allure.step("product_confirmation"):
            Logger.add_start_step(method="product_confirmation")
            self.click_checkout_button()
            Logger.add_end_step(url=self.driver.current_url, method="product_confirmation")

