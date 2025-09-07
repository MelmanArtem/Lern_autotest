import pytest
import allure
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

from pages.cart_page import CartPage #импорт страницы cart_page с классом CartPage
from pages.client_information_page import ClientInformationPage #импорт страницы client_information_page с классом ClientInformationPage
from pages.finish_page import FinishPage
from pages.login_page import LoginPage #импорт страницы login_page с классом LoginPage
from pages.main_page import MainPage #импорт страницы main_page с классом MainPage
from pages.payment_page import PaymentPage #импорт страницы payment_page с классом PaymentPage

# @pytest.mark.run(order=3) #Задается очередность выполнения теста
# @allure.description("Test buy product_1")
# def test_buy_product_1(set_up, set_group):
#     options = webdriver.ChromeOptions()
#     options.add_experimental_option("excludeSwitches", ["enable-logging"])
#     options.add_experimental_option("detach", True)
#     driver = webdriver.Chrome(options=options, service=ChromeService(ChromeDriverManager().install()))
#     print("Start test 1")
#
#     login = LoginPage(driver)
#     login.authorization()
#
#     main = MainPage(driver)
#     main.select_product_1()
#
#     cart = CartPage(driver)
#     cart.product_confirmation()
#
#     cip = ClientInformationPage(driver)
#     cip.input_information()
#
#     pay = PaymentPage(driver)
#     pay.payment()
#
#     finish = FinishPage(driver)
#     finish.finish_screenshot()
#
#     print("Finish test 1")
#     driver.quit()
#
# @pytest.mark.run(order=1) #Задается очередность выполнения теста
# def test_buy_product_2(set_up, set_group):
#     options = webdriver.ChromeOptions()
#     options.add_experimental_option("excludeSwitches", ["enable-logging"])
#     options.add_experimental_option("detach", True)
#     driver = webdriver.Chrome(options=options, service=ChromeService(ChromeDriverManager().install()))
#     print("Start test 2")
#
#     login = LoginPage(driver)
#     login.authorization()
#
#     finish = FinishPage(driver)
#     finish.finish_screenshot()
#
#     main = MainPage(driver)
#     main.select_product_2()
#
#     cart = CartPage(driver)
#     cart.product_confirmation()
#
#     print("Finish test 2")
#     driver.quit()

# @pytest.mark.run(order=2) #Задается очередность выполнения теста
@allure.description("Test buy product 3")
def test_buy_product_3(set_up, set_group):
    options = webdriver.ChromeOptions()
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    options.add_experimental_option("detach", True)
    driver = webdriver.Chrome(options=options, service=ChromeService(ChromeDriverManager().install()))
    print("Start test 3")

    login = LoginPage(driver)
    login.authorization()

    main = MainPage(driver)
    main.select_product_3()

    cart = CartPage(driver)
    cart.product_confirmation()

    print("Finish test 3")
    driver.quit()





