import allure

from config import RECIPES_URL
from pages.header_page import HeaderPage
from pages.login_page import LoginPage
from pages.main_page import MainPage


@allure.feature("Авторизация")
class TestSignin:
    @allure.title("Авторизация и переход на главную страницу")
    def test_signin_redirects_to_main_page(self, driver, registered_user):
        header_page = HeaderPage(driver)
        login_page = LoginPage(driver)
        main_page = MainPage(driver)

        header_page.click_signin()
        login_page.login(
            email=registered_user.email,
            password=registered_user.password,
        )

        assert main_page.current_url == RECIPES_URL
        assert header_page.is_logout_button_visible()
