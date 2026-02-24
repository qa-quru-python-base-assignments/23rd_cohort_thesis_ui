import allure
from selene import browser, have, be


class LoginPage:
    """Page Object для страницы авторизации Sauce Demo."""

    def open(self):
        with allure.step('Открыть страницу логина'):
            browser.open('/')
        return self

    def login(self, username: str, password: str):
        with allure.step(f'Войти как "{username}"'):
            browser.element('#user-name').should(be.visible).type(username)
            browser.element('#password').type(password)
            browser.element('#login-button').click()
        return self

    def should_be_logged_in(self):
        with allure.step('Проверить успешный вход — отображается страница Inventory'):
            browser.element('.inventory_list').should(be.visible)
        return self

    def should_have_error(self, text: str):
        with allure.step(f'Проверить сообщение об ошибке: "{text}"'):
            browser.element('[data-test="error"]').should(have.text(text))
        return self


login_page = LoginPage()
