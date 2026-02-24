import allure

from pages.login_page import login_page


@allure.epic('Auth')
@allure.feature('Login')
@allure.story('Авторизация пользователей на Sauce Demo')
class TestLogin:

    @allure.title('Успешный логин standard_user')
    @allure.tag('positive', 'smoke')
    @allure.severity(allure.severity_level.BLOCKER)
    def test_successful_login(self):
        login_page.open()
        login_page.login('standard_user', 'secret_sauce')
        login_page.should_be_logged_in()

    @allure.title('Логин заблокированного пользователя')
    @allure.tag('negative')
    @allure.severity(allure.severity_level.CRITICAL)
    def test_locked_out_user(self):
        login_page.open()
        login_page.login('locked_out_user', 'secret_sauce')
        login_page.should_have_error(
            'Epic sadface: Sorry, this user has been locked out.'
        )

    @allure.title('Логин с невалидными данными')
    @allure.tag('negative')
    @allure.severity(allure.severity_level.CRITICAL)
    def test_invalid_credentials(self):
        login_page.open()
        login_page.login('invalid_user', 'wrong_password')
        login_page.should_have_error(
            'Epic sadface: Username and password do not match any user in this service'
        )
