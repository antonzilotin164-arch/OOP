from selenium.webdriver.support import expected_conditions as EC

import select
import time
from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from webdriver_manager.chrome import ChromeDriverManager

from selenium.webdriver.common.keys import Keys

# Инициализация опций для Chrome
options = webdriver.ChromeOptions()
# options.add_argument("--start-maximized")  # Запуск в максимизированном режиме
options.add_argument("--incognito")  # Запуск в режиме инкогнито
options.add_experimental_option("detach", True)  # Оставить браузер открытым после завершения скрипта

# Инициализация драйвера
driver = webdriver.Chrome(options=options, service=ChromeService(ChromeDriverManager().install()))

class Test_1():
    def test_select_product(self):
        driver = webdriver.Chrome(
            options=options,
            service=ChromeService(ChromeDriverManager().install())
        )

        base_url = 'https://www.saucedemo.com/'
        driver.get(base_url)
        driver.maximize_window()
        time.sleep(3)

        print("Start Test")

        login_standard_user = 'standard_user'
        password_all = 'secret_sauce'

        user_name = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, "//input[@id='user-name']")))
        user_name.send_keys(login_standard_user)
        print('Input Login')

        password_value = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, "//input[@id='password']")))

        password_value.send_keys(password_all)
        print('Input Password')

        button_login = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, "//input[@id='login-button']")))
        button_login.click()
        print('Click Login Button')

        select_product = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, "//button[@id='add-to-cart-sauce-labs-backpack']")))
        select_product.click()
        print('Click Select')

        enter_shopping_cart = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, "//div[@id='shopping_cart_container']")))
        enter_shopping_cart.click()
        print('Click Enter Shopping Cart')

        success_test = WebDriverWait(driver, 30).until(EC.element_to_be_clickable((By.XPATH, "//span[@class='title']")))
        value_success_test = success_test.text
        assert value_success_test == "Your Cart"
        print('Success Test')





test = Test_1()
test.test_select_product()

