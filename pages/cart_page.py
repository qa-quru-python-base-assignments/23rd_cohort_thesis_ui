import allure
from selene import browser, have, be


class CartPage:
    """Page Object для страницы корзины."""

    def should_have_item(self, item_name: str):
        with allure.step(f'Проверить наличие товара "{item_name}" в корзине'):
            browser.all('.cart_item').element_by(
                have.text(item_name)
            ).should(be.visible)
        return self

    def should_have_items_count(self, count: int):
        with allure.step(f'Проверить количество товаров в корзине: {count}'):
            browser.all('.cart_item').should(have.size(count))
        return self

    def should_be_empty(self):
        with allure.step('Проверить, что корзина пуста'):
            browser.all('.cart_item').should(have.size(0))
        return self

    def remove_item(self, item_name: str):
        with allure.step(f'Удалить товар "{item_name}" из корзины'):
            item = browser.all('.cart_item').element_by(
                have.text(item_name)
            )
            item.element('button').click()
        return self

    def checkout(self):
        with allure.step('Нажать кнопку Checkout'):
            browser.element('#checkout').click()
        return self


cart_page = CartPage()
