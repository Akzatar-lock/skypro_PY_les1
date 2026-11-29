import allure

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.login_page import LoginPage
from pages.main_page import MainPage


@allure.title("Проверка оформления заказа в интернет-магазине")
@allure.description("Тест проверяет полный сценарий покупки трех товаров")
@allure.feature("Интернет-магазин")
@allure.severity(allure.severity_level.CRITICAL)
def test_shop(firefox_driver):
    login_page = LoginPage(firefox_driver)
    with allure.step("Открыть страницу авторизации"):
        login_page.open()

    with allure.step("Авторизоваться (standard_user)"):
        login_page.login("standard_user", "secret_sauce")

    main_page = MainPage(firefox_driver)
    with allure.step("Добавить 'Sauce Labs Backpack' в корзину"):
        main_page.add_to_cart("Sauce Labs Backpack")
    with allure.step("Добавить 'Sauce Labs Bolt T-Shirt' в корзину"):
        main_page.add_to_cart("Sauce Labs Bolt T-Shirt")
    with allure.step("Добавить 'Sauce Labs Onesie' в корзину"):
        main_page.add_to_cart("Sauce Labs Onesie")
    with allure.step("Перейти в корзину"):
        main_page.go_to_cart()

    cart_page = CartPage(firefox_driver)
    with allure.step("Начать оформление заказа"):
        cart_page.checkout()

    checkout_page = CheckoutPage(firefox_driver)
    with allure.step("Заполнить форму оформления заказа"):
        checkout_page.fill_form("Иван", "Петров", "123456")

    with allure.step("Проверить итоговую сумму заказа"):
        total = checkout_page.get_total()
        assert total == "$58.29"
