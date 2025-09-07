import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from base.base_class import Base
from utilities.logger import Logger


class PaymentPage(Base):

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    #Locators - локаторы элементов, которые находятся на странице Авторизации
    finish_button = "//button[@id='finish']"

    thank_word = "//h2[@class='complete-header']" #локатор проверочной фразы

    #Getters - методы, которые будут осуществлять поиск элементов, по локаторам, используя определенные условия поиска, и возвращающие результат данного поиска.
    def get_finish_button(self):
        return WebDriverWait(self.driver, 10).until(expected_conditions.element_to_be_clickable((By.XPATH, self.finish_button)))

    def get_main_word(self):
        return WebDriverWait(self.driver, 10).until(expected_conditions.element_to_be_clickable((By.XPATH, self.thank_word)))

    #Actions - методы, которые будут принимать результат поиска от Getters и производить требуемой действие, например кликать или вводить требуемую информацию.
    def click_finish_button(self):
        self.get_finish_button().click()
        print("Клик по кнопке 'Finish'")

    #Methods - метод, содержащий список Actions, представленных в виде действий, например один метод может включать в себя несколько действий: вести логин, ввести пароль, нажать кнопку "Войти"
    def payment(self):
        Logger.add_start_step(method="payment")
        self.get_current_url()
        self.click_finish_button()
        self.asset_word(self.get_main_word(), "Thank you for your order!")
        Logger.add_end_step(url=self.driver.current_url, method="payment")


