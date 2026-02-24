import allure

from pages.cart_page import cart_page
from pages.inventory_page import inventory_page
from pages.login_page import login_page


@allure.epic('Shopping')
@allure.feature('Cart')
@allure.story('Управление товарами в корзине')
class TestCart:

    def _login(self):
        """Вспомогательный метод для авторизации."""
        login_page.open()
        login_page.login('standard_user', 'secret_sauce')

    @allure.title('Добавление одного товара в корзину')
    @allure.tag('positive', 'smoke')
    @allure.severity(allure.severity_level.CRITICAL)
    def test_add_item_to_cart(self):
        self._login()

        inventory_page.add_to_cart('Sauce Labs Backpack')
        inventory_page.should_have_cart_count(1)

        inventory_page.open_cart()
        cart_page.should_have_item('Sauce Labs Backpack')
        cart_page.should_have_items_count(1)

    @allure.title('Удаление товара из корзины')
    @allure.tag('positive')
    @allure.severity(allure.severity_level.NORMAL)
    def test_remove_item_from_cart(self):
        self._login()

        inventory_page.add_to_cart('Sauce Labs Bike Light')
        inventory_page.should_have_cart_count(1)

        inventory_page.remove_from_cart('Sauce Labs Bike Light')
        inventory_page.should_not_have_cart_badge()

    @allure.title('Добавление нескольких товаров в корзину')
    @allure.tag('positive')
    @allure.severity(allure.severity_level.CRITICAL)
    def test_add_multiple_items_to_cart(self):
        self._login()

        inventory_page.add_to_cart('Sauce Labs Backpack')
        inventory_page.add_to_cart('Sauce Labs Bolt T-Shirt')
        inventory_page.add_to_cart('Sauce Labs Onesie')
        inventory_page.should_have_cart_count(3)

        inventory_page.open_cart()
        cart_page.should_have_item('Sauce Labs Backpack')
        cart_page.should_have_item('Sauce Labs Bolt T-Shirt')
        cart_page.should_have_item('Sauce Labs Onesie')
        cart_page.should_have_items_count(3)
