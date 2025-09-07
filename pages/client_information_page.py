import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from base.base_class import Base
from utilities.logger import Logger


class ClientInformationPage(Base):

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    #Locators - локаторы элементов, которые находятся на странице Авторизации
    first_name = "//input[@id='first-name']"
    last_name = "//input[@id='last-name']"
    postal_code = "//input[@id='postal-code']"
    continue_button = "//input[@id='continue']"

    #Getters - методы, которые будут осуществлять поиск элементов, по локаторам, используя определенные условия поиска, и возвращающие результат данного поиска.
    def get_first_name(self):
        return WebDriverWait(self.driver, 10).until(expected_conditions.element_to_be_clickable((By.XPATH, self.first_name)))

    def get_last_name(self):
        return WebDriverWait(self.driver, 10).until(expected_conditions.element_to_be_clickable((By.XPATH, self.last_name)))

    def get_postal_code(self):
        return WebDriverWait(self.driver, 10).until(expected_conditions.element_to_be_clickable((By.XPATH, self.postal_code)))

    def get_continue_button(self):
        return WebDriverWait(self.driver, 10).until(expected_conditions.element_to_be_clickable((By.XPATH, self.continue_button)))

    #Actions - методы, которые будут принимать результат поиска от Getters и производить требуемой действие, например кликать или вводить требуемую информацию.
    def input_first_name(self, first_name):
        self.get_first_name().send_keys(first_name)
        print("Ввод имени")

    def input_last_name(self, last_name):
        self.get_last_name().send_keys(last_name)
        print("Ввод фамилии")

    def input_postal_code(self, postal_code):
        self.get_postal_code().send_keys(postal_code)
        print("Ввод почтового кода")

    def click_continue_button(self):
        self.get_continue_button().click()
        print("Клик по кнопке 'CONTINUE'")

    #Methods - метод, содержащий список Actions, представленных в виде действий, например один метод может включать в себя несколько действий: вести логин, ввести пароль, нажать кнопку "Войти"
    def input_information(self):
        Logger.add_start_step(method="input_information")
        self.get_current_url()
        self.input_first_name("Artem")
        self.input_last_name("Melman")
        self.input_postal_code("108851")
        self.click_continue_button()
        Logger.add_end_step(url=self.driver.current_url, method="input_information")

