# Sauce Demo UI Автотесты

<p align="center">
  <img src="https://opensource.saucelabs.com/sauce-togo/img/logo-saucelabs.png" alt="Sauce Demo" width="200"/>
</p>

## 📑 Содержание

- [Технологии и инструменты](#-технологии-и-инструменты)
- [Покрытый функционал](#-покрытый-функционал)
- [Структура проекта](#-структура-проекта)
- [Запуск тестов](#-запуск-тестов)
- [Сборка в Jenkins](#-сборка-в-jenkins)
- [Allure отчёт](#-allure-отчёт)
- [Уведомление в Telegram](#-уведомление-в-telegram)

---

## 💻 Технологии и инструменты

<p align="center">
  <a href="https://www.python.org/"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg" width="50" height="50" alt="Python"/></a>
  <a href="https://docs.pytest.org/"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/pytest/pytest-original.svg" width="50" height="50" alt="Pytest"/></a>
  <a href="https://yashaka.github.io/selene/"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/selenium/selenium-original.svg" width="50" height="50" alt="Selene"/></a>
  <a href="https://aerokube.com/selenoid/"><img src="https://avatars.githubusercontent.com/u/26328913?s=200&v=4" width="50" height="50" alt="Selenoid"/></a>
  <a href="https://allurereport.org/"><img src="https://avatars.githubusercontent.com/u/5879127?s=200&v=4" width="50" height="50" alt="Allure"/></a>
  <a href="https://www.jenkins.io/"><img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/jenkins/jenkins-original.svg" width="50" height="50" alt="Jenkins"/></a>
  <a href="https://telegram.org/"><img src="https://upload.wikimedia.org/wikipedia/commons/8/82/Telegram_logo.svg" width="50" height="50" alt="Telegram"/></a>
</p>

| Инструмент                                                 | Описание                                            |
|------------------------------------------------------------|-----------------------------------------------------|
| [Python](https://www.python.org/)                          | Язык программирования                               |
| [Pytest](https://docs.pytest.org/)                         | Фреймворк для запуска тестов                        |
| [Selene](https://yashaka.github.io/selene/)                | Обёртка над Selenium для лаконичного UI-тестирования|
| [Selenium](https://www.selenium.dev/)                      | Инструмент для управления браузером                 |
| [Selenoid](https://aerokube.com/selenoid/)                 | Удалённый запуск браузеров в контейнерах            |
| [Allure Report](https://allurereport.org/)                 | Генерация наглядных отчётов                         |
| [Jenkins](https://www.jenkins.io/)                         | CI/CD сервер для запуска тестов                     |
| [Telegram Bot](https://core.telegram.org/bots)             | Уведомления о результатах прогона                   |

---

## ✅ Покрытый функционал

Автотесты покрывают UI интернет-магазина [Sauce Demo](https://www.saucedemo.com/) с использованием паттерна **Page Object Model**.

### 🔐 Авторизация — `test_login.py` (3 теста)

- ✅ Успешный логин standard_user
- ✅ Логин заблокированного пользователя — проверка сообщения об ошибке
- ✅ Логин с невалидными данными — проверка сообщения об ошибке

### 🛒 Корзина — `test_cart.py` (3 теста)

- ✅ Добавление одного товара в корзину — проверка бейджа и содержимого
- ✅ Удаление товара из корзины — проверка отсутствия бейджа
- ✅ Добавление нескольких товаров — проверка количества и состава

### 📦 Оформление заказа — `test_checkout.py` (2 теста)

- ✅ Полный E2E флоу оформления заказа — от добавления товара до подтверждения
- ✅ Ошибка при checkout без заполнения данных

### 🔍 Каждый тест включает

- Детализированные **шаги** через `allure.step()`
- **Аннотации** Allure (`@allure.epic`, `@allure.feature`, `@allure.story`, `@allure.tag`, `@allure.severity`)
- **Вложения** после теста: скриншот, HTML-код страницы, логи браузера, видео из Selenoid

---

## 📂 Структура проекта

```
sauce_demo_ui_testing/
├── conftest.py                  # Фикстуры: настройка Selenoid, браузера, Allure-аттачей
├── pytest.ini                   # Конфигурация Pytest (testpaths, alluredir)
├── requirements.txt             # Зависимости проекта
├── .env                         # Переменные окружения (Selenoid host, login, password)
├── .gitignore                   # Исключения для git
│
├── pages/                       # Page Objects
│   ├── __init__.py
│   ├── login_page.py            # Страница авторизации
│   ├── inventory_page.py        # Страница каталога товаров
│   ├── cart_page.py             # Страница корзины
│   └── checkout_page.py         # Страница оформления заказа
│
├── tests/                       # Тестовые модули
│   ├── __init__.py
│   ├── test_login.py            # Тесты авторизации (3 теста)
│   ├── test_cart.py             # Тесты корзины (3 теста)
│   └── test_checkout.py         # Тесты оформления заказа (2 теста)
│
└── utils/                       # Утилиты
    ├── __init__.py
    └── attach.py                # Allure-аттачи: скриншот, HTML, логи, видео
```

---

## 🚀 Запуск тестов

### Локальный запуск

```bash
# Установка зависимостей
pip install -r requirements.txt

# Запуск всех тестов
pytest

# Запуск конкретного модуля
pytest tests/test_login.py
pytest tests/test_cart.py
pytest tests/test_checkout.py

# Запуск с указанием версии Chrome
pytest --chrome_version=128.0

# Генерация Allure отчёта
allure serve allure-results
```

### Переменные окружения

Создайте файл `.env` в корне проекта:

```env
SELENOID_HOST=selenoid.autotests.cloud
SELENOID_LOGIN=user1
SELENOID_PASSWORD=1234
```

---

## <img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/jenkins/jenkins-original.svg" width="25" height="25"/> Сборка в Jenkins

> Ссылка на Job: [Jenkins Job](https://jenkins.autotests.cloud/job/023-pilaabo-thesis_ui)

<!-- Раскомментировать и добавить скриншот: -->
<!-- ![Jenkins Job](screenshots/jenkins_job.png) -->

---

## <img src="https://avatars.githubusercontent.com/u/5879127?s=200&v=4" width="25" height="25"/> Allure отчёт

> Ссылка на Allure Report: [Allure Report](https://jenkins.autotests.cloud/job/023-pilaabo-thesis_ui/allure)

![Allure Overview](screenshots/allure_overview.png)
![Allure Suites](screenshots/allure_suites.png)

### Отчёт содержит

- **Epic / Feature / Story** — группировка тестов по бизнес-логике (`Auth → Login`, `Shopping → Cart`, `Shopping → Checkout`)
- **Шаги (Steps)** — детализированные шаги выполнения через `allure.step()`
- **Вложения** — скриншот, HTML-код страницы, логи браузера, видео из Selenoid

---

## <img src="https://upload.wikimedia.org/wikipedia/commons/8/82/Telegram_logo.svg" width="25" height="25"/> Уведомление в Telegram

![Telegram Notification](screenshots/telegram_notification.png)

После прохождения тестов бот отправляет уведомление в Telegram-чат с результатами прогона.
