import os

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions

from config import BASE_URL, BROWSER_VERSION, SELENOID_URL
from data.test_data import UserData, generate_user_data
from pages.header_page import HeaderPage
from pages.login_page import LoginPage
from pages.signup_page import SignupPage


def _get_selenoid_url() -> str:
    return os.getenv("SELENOID_URL", SELENOID_URL)


@pytest.fixture
def driver():
    options = ChromeOptions()
    options.set_capability("browserName", "chrome")
    options.set_capability("browserVersion", BROWSER_VERSION)
    options.set_capability(
        "selenoid:options",
        {"enableVNC": False, "enableVideo": False},
    )

    browser = webdriver.Remote(
        command_executor=_get_selenoid_url(),
        options=options,
    )
    browser.maximize_window()
    browser.get(BASE_URL)

    yield browser

    browser.quit()


@pytest.fixture
def user_data() -> UserData:
    return generate_user_data()


@pytest.fixture
def registered_user(driver, user_data) -> UserData:
    header_page = HeaderPage(driver)
    signup_page = SignupPage(driver)

    header_page.click_create_account()
    signup_page.register_user(
        first_name=user_data.first_name,
        last_name=user_data.last_name,
        username=user_data.username,
        email=user_data.email,
        password=user_data.password,
    )

    return user_data


@pytest.fixture
def authorized_user(driver, registered_user) -> UserData:
    login_page = LoginPage(driver)

    login_page.login(
        email=registered_user.email,
        password=registered_user.password,
    )

    return registered_user
