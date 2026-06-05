import allure

from config import SIGNIN_URL
from data.test_data import generate_user_data
from pages.header_page import HeaderPage
from pages.login_page import LoginPage
from pages.signup_page import SignupPage


@allure.feature("Создание аккаунта")
class TestSignup:
    @allure.title("Создание аккаунта и переход на страницу авторизации")
    def test_create_account_redirects_to_signin(self, driver):
        user = generate_user_data()
        header_page = HeaderPage(driver)
        signup_page = SignupPage(driver)
        login_page = LoginPage(driver)

        header_page.click_create_account()
        signup_page.register_user(
            first_name=user.first_name,
            last_name=user.last_name,
            username=user.username,
            email=user.email,
            password=user.password,
        )

        login_page.wait_for_url(SIGNIN_URL)

        assert login_page.is_login_form_visible()
