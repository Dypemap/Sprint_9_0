import allure

from config import SIGNIN_URL, SIGNUP_URL
from locators.signup_page_locators import SignupPageLocators
from pages.base_page import BasePage


class SignupPage(BasePage):
    @allure.step("Открыть страницу регистрации")
    def open(self):
        self.open_url(SIGNUP_URL)

    @allure.step("Заполнить форму регистрации")
    def fill_registration_form(
        self,
        first_name: str,
        last_name: str,
        username: str,
        email: str,
        password: str,
    ):
        self.fill(SignupPageLocators.FIRST_NAME_INPUT, first_name)
        self.fill(SignupPageLocators.LAST_NAME_INPUT, last_name)
        self.fill(SignupPageLocators.USERNAME_INPUT, username)
        self.fill(SignupPageLocators.EMAIL_INPUT, email)
        self.fill(SignupPageLocators.PASSWORD_INPUT, password)

    @allure.step("Нажать кнопку «Создать аккаунт»")
    def submit_registration(self):
        self.wait_until_enabled(SignupPageLocators.SUBMIT_BUTTON)
        self.click(SignupPageLocators.SUBMIT_BUTTON)
        self.wait_for_url(SIGNIN_URL)

    @allure.step("Зарегистрировать пользователя")
    def register_user(
        self,
        first_name: str,
        last_name: str,
        username: str,
        email: str,
        password: str,
    ):
        self.is_registration_form_visible()
        self.fill_registration_form(
            first_name, last_name, username, email, password
        )
        self.submit_registration()

    @allure.step("Проверить видимость формы регистрации")
    def is_registration_form_visible(self) -> bool:
        return self.is_element_visible(SignupPageLocators.PAGE_TITLE)
