import allure

from pages.calculator_page import CalculatorPage


@allure.title("Проверка работы калькулятора с задержкой")
@allure.description("Тест проверяет, что калькулятор корректно считает 7+8=15")
@allure.feature("Калькулятор")
@allure.severity(allure.severity_level.CRITICAL)
def test_calculator(chrome_driver):
    page = CalculatorPage(chrome_driver)

    with allure.step("Открыть страницу калькулятора"):
        page.open()

    with allure.step("Установить задержку 45 секунд"):
        page.set_delay(45)

    with allure.step("Ввести выражение 7 + 8"):
        page.click_button("7")
        page.click_button("+")
        page.click_button("8")

    with allure.step("Нажать кнопку '='"):
        page.click_button("=")

    with allure.step("Проверить, что результат равен 15"):
        result = page.wait_for_result("15")
        assert result == "15"
