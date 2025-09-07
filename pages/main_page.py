import time
import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from base.base_class import Base
from utilities.logger import Logger


class MainPage(Base):

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver

    #Locators - локаторы элементов, которые находятся на странице Авторизации
    add_to_cart_prod_1 = "//button[@id='add-to-cart-sauce-labs-backpack']"
    add_to_cart_prod_2 = "//button[@id='add-to-cart-sauce-labs-bike-light']"
    add_to_cart_prod_3 = "//button[@id='add-to-cart-sauce-labs-bolt-t-shirt']"
    cart = "//div[@id='shopping_cart_container']"
    burger_menu = "//button[@id='react-burger-menu-btn']"
    link_about = "//a[@id='about_sidebar_link']"

    #Getters - методы, которые будут осуществлять поиск элементов, по локаторам, используя определенные условия поиска, и возвращающие результат данного поиска.
    def get_add_to_cart_prod_1(self):
        return WebDriverWait(self.driver, 10).until(expected_conditions.element_to_be_clickable((By.XPATH, self.add_to_cart_prod_1)))
    def get_add_to_cart_prod_2(self):
        return WebDriverWait(self.driver, 10).until(expected_conditions.element_to_be_clickable((By.XPATH, self.add_to_cart_prod_2)))
    def get_add_to_cart_prod_3(self):
        return WebDriverWait(self.driver, 10).until(expected_conditions.element_to_be_clickable((By.XPATH, self.add_to_cart_prod_3)))


    def get_cart(self):
        return WebDriverWait(self.driver, 10).until(expected_conditions.element_to_be_clickable((By.XPATH, self.cart)))

    def get_burger_menu(self):
        return WebDriverWait(self.driver, 10).until(expected_conditions.element_to_be_clickable((By.XPATH, self.burger_menu)))

    def get_link_about(self):
        return WebDriverWait(self.driver, 10).until(expected_conditions.element_to_be_clickable((By.XPATH, self.link_about)))

    #Actions - методы, которые будут принимать результат поиска от Getters и производить требуемой действие, например кликать или вводить требуемую информацию.
    def click_add_to_cart_prod_1(self):
        self.get_add_to_cart_prod_1().click()
        print("Выбор продукта №1")

    def click_add_to_cart_prod_2(self):
        self.get_add_to_cart_prod_2().click()
        print("Выбор продукта №2")

    def click_add_to_cart_prod_3(self):
        self.get_add_to_cart_prod_3().click()
        print("Выбор продукта №3")

    def click_cart(self):
        self.get_cart().click()
        print("Клик по корзине")

    def click_burger_menu(self):
        self.get_burger_menu().click()
        print("Клик по Бургер меню")

    def click_link_about(self):
        self.get_link_about().click()
        print("Клик по About")

    #Methods - метод, содержащий список Actions, представленных в виде действий, например один метод может включать в себя несколько действий: вести логин, ввести пароль, нажать кнопку "Войти"
    def select_product_1(self):
        with allure.step("Select product 1"):
            Logger.add_start_step(method="select_product_1")
            self.click_add_to_cart_prod_1()
            self.click_cart()
            self.get_current_url()
            Logger.add_end_step(url=self.driver.current_url, method="select_product_1")

    def select_product_2(self):
        with allure.step("Select product 2"):
            Logger.add_start_step(method="select_product_2")
            self.click_add_to_cart_prod_1()
            self.click_cart()
            self.get_current_url()
            Logger.add_end_step(url=self.driver.current_url, method="select_product_2")

    def select_product_3(self):
        with allure.step("Select product 3"):
            Logger.add_start_step(method="select_product_3")
            self.click_add_to_cart_prod_1()
            self.click_cart()
            self.get_current_url()
            Logger.add_end_step(url=self.driver.current_url, method="select_product_3")

    def select_burger_menu(self):
        with allure.step("Select burger menu"):
            Logger.add_start_step(method="select_burger_menu")
            self.get_current_url()
            self.click_burger_menu()
            self.click_link_about()
            Logger.add_end_step(url=self.driver.current_url, method="select_burger_menu")


