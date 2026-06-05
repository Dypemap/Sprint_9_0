import allure

from config import RECIPES_URL, SIGNIN_URL
from locators.login_page_locators import LoginPageLocators
from pages.base_page import BasePage


class LoginPage(BasePage):
    @allure.step("Открыть страницу авторизации")
    def open(self):
        self.open_url(SIGNIN_URL)

    @allure.step("Заполнить форму авторизации")
    def fill_login_form(self, email: str, password: str):
        self.fill(LoginPageLocators.EMAIL_INPUT, email)
        self.fill(LoginPageLocators.PASSWORD_INPUT, password)

    @allure.step("Нажать кнопку «Войти»")
    def submit_login(self):
        self.wait_until_enabled(LoginPageLocators.SUBMIT_BUTTON)
        self.click(LoginPageLocators.SUBMIT_BUTTON)

    @allure.step("Авторизоваться")
    def login(self, email: str, password: str):
        self.open()
        self.fill_login_form(email, password)
        self.submit_login()
        self.wait_for_url(RECIPES_URL)

    @allure.step("Проверить видимость формы авторизации")
    def is_login_form_visible(self) -> bool:
        return self.is_element_visible(LoginPageLocators.PAGE_TITLE)
