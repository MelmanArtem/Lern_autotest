import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from base.base_class import Base
from utilities.logger import Logger


class FinishPage(Base):

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    #Locators - локаторы элементов, которые находятся на странице Авторизации

    #Getters - методы, которые будут осуществлять поиск элементов, по локаторам, используя определенные условия поиска, и возвращающие результат данного поиска.

    #Actions - методы, которые будут принимать результат поиска от Getters и производить требуемой действие, например кликать или вводить требуемую информацию.

    #Methods - метод, содержащий список Actions, представленных в виде действий, например один метод может включать в себя несколько действий: вести логин, ввести пароль, нажать кнопку "Войти"
    def finish_screenshot(self):
        Logger.add_start_step(method="finish_screenshot")
        self.get_current_url()
        self.asset_url("https://www.saucedemo.com/checkout-complete.html")
        self.get_screenshot()
        Logger.add_end_step(url=self.driver.current_url, method="finish_screenshot")


