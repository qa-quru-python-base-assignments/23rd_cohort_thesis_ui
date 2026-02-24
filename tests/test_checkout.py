import allure

from pages.cart_page import cart_page
from pages.checkout_page import checkout_page
from pages.inventory_page import inventory_page
from pages.login_page import login_page


@allure.epic('Shopping')
@allure.feature('Checkout')
@allure.story('Оформление заказа')
class TestCheckout:

    def _login_and_add_to_cart(self):
        """Авторизация и добавление товара в корзину."""
        login_page.open()
        login_page.login('standard_user', 'secret_sauce')
        inventory_page.add_to_cart('Sauce Labs Backpack')
        inventory_page.open_cart()

    @allure.title('Полный флоу оформления заказа')
    @allure.tag('positive', 'e2e')
    @allure.severity(allure.severity_level.BLOCKER)
    def test_complete_checkout_flow(self):
        self._login_and_add_to_cart()

        cart_page.should_have_item('Sauce Labs Backpack')
        cart_page.checkout()

        checkout_page.fill_info('Ivan', 'Petrov', '123456')
        checkout_page.continue_checkout()
        checkout_page.finish()
        checkout_page.should_have_complete_header('Thank you for your order!')

    @allure.title('Ошибка при checkout без заполнения данных')
    @allure.tag('negative')
    @allure.severity(allure.severity_level.NORMAL)
    def test_checkout_without_info(self):
        self._login_and_add_to_cart()

        cart_page.checkout()
        checkout_page.continue_checkout()
        checkout_page.should_have_error('Error: First Name is required')
