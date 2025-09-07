from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from pages.login_page import LoginPage #импорт страницы login_page с классом LoginPage
from pages.main_page import MainPage #импорт страницы main_page с классом MainPage


def test_link_about(set_group):
    options = webdriver.ChromeOptions()
    options.add_experimental_option("excludeSwitches", ["enable-logging"])
    options.add_experimental_option("detach", True)
    driver = webdriver.Chrome(options=options, service=ChromeService(ChromeDriverManager().install()))

    print("Start test")

    login = LoginPage(driver)
    login.authorization()

    main = MainPage(driver)
    main.select_burger_menu()

    print("Finish test")
