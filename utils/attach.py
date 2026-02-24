import allure
from selene import browser


def add_screenshot():
    """Прикрепляет скриншот страницы к Allure отчёту."""
    allure.attach(
        browser.driver.get_screenshot_as_png(),
        name='screenshot',
        attachment_type=allure.attachment_type.PNG,
    )


def add_html():
    """Прикрепляет HTML-код страницы к Allure отчёту."""
    allure.attach(
        browser.driver.page_source,
        name='page_source',
        attachment_type=allure.attachment_type.HTML,
    )


def add_logs():
    """Прикрепляет логи браузера к Allure отчёту."""
    log = "".join(f'{text}\n' for text in browser.driver.execute("getLog", {'type': 'browser'})['value'])
    allure.attach(log, 'browser_logs', allure.attachment_type.TEXT, '.log')


def add_video(selenoid_host):
    """Прикрепляет видео прохождения теста из Selenoid к Allure отчёту."""
    video_url = f"https://{selenoid_host}/video/" + browser.driver.session_id + ".mp4"
    html = "<html><body><video width='100%' height='100%' controls autoplay><source src='" \
           + video_url \
           + "' type='video/mp4'></video></body></html>"
    allure.attach(html, 'video_' + browser.driver.session_id, allure.attachment_type.HTML, '.html')
