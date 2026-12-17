import pytest

from pages.login_page import LoginPage
from pages.order_feed_page import OrderFeedPage
from selenium.webdriver.support.wait import WebDriverWait
from utils.browser_factory import BrowserFactory
from utils.api_client import ApiClient
from utils.user_generator import (
    generate_random_email,
    generate_random_password,
    generate_random_name,
)


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="chrome",
        help="Браузер для запуска тестов: chrome или firefox",
    )


@pytest.fixture(scope="function")
def driver(request):
    browser_name = request.config.getoption("--browser")
    driver = BrowserFactory.create_driver(browser_name)
    yield driver
    driver.quit()


@pytest.fixture(scope="function")
def new_user():
    client = ApiClient()
    email = generate_random_email()
    password = generate_random_password()
    name = generate_random_name()

    response = client.create_user(email, password, name)
    access_token = response.get("accessToken")

    yield {
        "email": email,
        "password": password,
        "name": name,
        "access_token": access_token,
    }

    if access_token:
        client.delete_user(access_token)


@pytest.fixture(scope="function")
def authorized_user(driver, new_user):
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.enter_email(new_user["email"])
    login_page.enter_password(new_user["password"])
    login_page.click_login_button()

    WebDriverWait(driver, 5).until(
        lambda d: "/login" not in d.current_url
    )
    return new_user

@pytest.fixture(scope="function")
def authorized_user_with_order(driver, authorized_user):

    feed_page = OrderFeedPage(driver)
    order_id = feed_page.place_order_and_get_number()

    authorized_user["order_id"] = order_id
    return authorized_user