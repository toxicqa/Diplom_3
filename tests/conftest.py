import time
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from helpers.api_helper import create_user, delete_user
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage
from pages.login_page import LoginPage


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Браузер: chrome или firefox",
    )


@pytest.fixture(scope="function")
def driver(request):
    browser = request.config.getoption("--browser").lower()

    if browser == "firefox":
        options = webdriver.FirefoxOptions()
        options.add_argument("--width=1920")
        options.add_argument("--height=1080")
        driver = webdriver.Firefox(
            service=FirefoxService(GeckoDriverManager().install()),
            options=options,
        )
    else:
        options = webdriver.ChromeOptions()
        options.add_argument("--window-size=1920,1080")
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        driver = webdriver.Chrome(
            service=ChromeService(ChromeDriverManager().install()),
            options=options,
        )

    driver.implicitly_wait(3)
    yield driver
    driver.quit()


@pytest.fixture
def main_page(driver):
    page = MainPage(driver)
    page.open()
    return page


@pytest.fixture
def order_feed_page(driver):
    return OrderFeedPage(driver)


@pytest.fixture
def login_page(driver):
    return LoginPage(driver)


@pytest.fixture
def registered_user():
    """Создаёт пользователя через API и удаляет после теста."""
    user = create_user()
    yield user
    try:
        delete_user(user["access_token"])
    except Exception:
        pass


@pytest.fixture
def authorized_driver(driver, registered_user, login_page):
    """Драйвер с уже залогиненным пользователем."""
    login_page.open()
    time.sleep(1)
    # Закрываем возможный оверлей модалки
    try:
        driver.execute_script(
            "document.querySelectorAll('.Modal_modal_overlay__x2ZCr').forEach(e => e.remove());"
        )
    except Exception:
        pass
    login_page.login(registered_user["email"], registered_user["password"])
    time.sleep(2)
    return driver
