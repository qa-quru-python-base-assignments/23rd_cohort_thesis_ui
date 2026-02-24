import os

import pytest
from dotenv import load_dotenv
from selene import browser
from selenium.webdriver import Remote
from selenium.webdriver.chrome.options import Options

from utils import attach


def pytest_addoption(parser):
    parser.addoption(
        '--chrome_version',
        action='store',
        default='128.0',
        help='Версия браузера Google Chrome',
    )


@pytest.fixture(scope='session')
def chrome_version(request):
    return request.config.getoption('--chrome_version')


@pytest.fixture(scope='session')
def selenoid_settings():
    load_dotenv()
    return {
        'host': os.getenv('SELENOID_HOST'),
        'login': os.getenv('SELENOID_LOGIN'),
        'password': os.getenv('SELENOID_PASSWORD'),
    }


@pytest.fixture(autouse=True)
def browser_management(selenoid_settings, chrome_version):
    """
    Фикстура для настройки и управления браузером через Selenoid.
    - Подключается к Selenoid с VNC и видеозаписью
    - Устанавливает base_url, timeout, размер окна
    - После теста: скриншот, HTML, логи, видео → Allure
    - Закрывает браузер для чистого состояния
    """
    options = Options()
    options.set_capability('browserName', 'chrome')
    options.set_capability('browserVersion', chrome_version)
    options.set_capability('selenoid:options', {
        'enableVNC': True,
        'enableVideo': True,
    })
    options.page_load_strategy = 'eager'

    selenoid_host, selenoid_login, selenoid_password = selenoid_settings.values()
    driver = Remote(
        command_executor=f'https://{selenoid_login}:{selenoid_password}@{selenoid_host}/wd/hub',
        options=options,
    )

    browser.config.driver = driver
    browser.config.base_url = 'https://www.saucedemo.com'
    browser.config.timeout = 6
    browser.config.window_width = 1920
    browser.config.window_height = 1080

    yield

    attach.add_screenshot()
    attach.add_html()
    attach.add_logs()
    attach.add_video(selenoid_host)

    browser.quit()
