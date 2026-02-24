import allure
from selene import browser, have, be


class InventoryPage:
    """Page Object для страницы каталога товаров."""

    def open(self):
        with allure.step('Открыть страницу каталога'):
            browser.open('/inventory.html')
        return self

    def add_to_cart(self, item_name: str):
        with allure.step(f'Добавить товар "{item_name}" в корзину'):
            item = browser.all('.inventory_item').element_by(
                have.text(item_name)
            )
            item.element('button').click()
        return self

    def remove_from_cart(self, item_name: str):
        with allure.step(f'Убрать товар "{item_name}" из корзины'):
            item = browser.all('.inventory_item').element_by(
                have.text(item_name)
            )
            item.element('button').click()
        return self

    def open_cart(self):
        with allure.step('Открыть корзину'):
            browser.element('.shopping_cart_link').click()
        return self

    def should_have_cart_count(self, count: int):
        with allure.step(f'Проверить количество товаров в бейдже корзины: {count}'):
            browser.element('.shopping_cart_badge').should(
                have.text(str(count))
            )
        return self

    def should_not_have_cart_badge(self):
        with allure.step('Проверить, что бейдж корзины отсутствует'):
            browser.element('.shopping_cart_badge').should(be.not_.visible)
        return self

    def sort_by(self, option_text: str):
        with allure.step(f'Отсортировать товары: "{option_text}"'):
            browser.element('.product_sort_container').click()
            browser.element('.product_sort_container').element(
                f'option[value="{option_text}"]'
            ).click()
        return self

    def get_item_names(self):
        return browser.all('.inventory_item_name')

    def get_item_prices(self):
        return browser.all('.inventory_item_price')


inventory_page = InventoryPage()
