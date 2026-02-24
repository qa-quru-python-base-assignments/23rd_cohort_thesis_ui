import allure
from selene import browser, have


class CheckoutPage:
    """Page Object для страницы оформления заказа."""

    def fill_info(self, first_name: str, last_name: str, postal_code: str):
        with allure.step(f'Заполнить данные: {first_name} {last_name}, {postal_code}'):
            browser.element('#first-name').type(first_name)
            browser.element('#last-name').type(last_name)
            browser.element('#postal-code').type(postal_code)
        return self

    def continue_checkout(self):
        with allure.step('Нажать Continue'):
            browser.element('#continue').click()
        return self

    def finish(self):
        with allure.step('Нажать Finish'):
            browser.element('#finish').click()
        return self

    def should_have_complete_header(self, text: str):
        with allure.step(f'Проверить заголовок завершения: "{text}"'):
            browser.element('.complete-header').should(have.text(text))
        return self

    def should_have_error(self, text: str):
        with allure.step(f'Проверить ошибку: "{text}"'):
            browser.element('[data-test="error"]').should(have.text(text))
        return self


checkout_page = CheckoutPage()
