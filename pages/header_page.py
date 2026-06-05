import allure

from config import SIGNUP_URL
from locators.header_locators import HeaderLocators
from pages.base_page import BasePage


class HeaderPage(BasePage):
    @allure.step("Нажать кнопку «Создать аккаунт»")
    def click_create_account(self):
        self.click(HeaderLocators.CREATE_ACCOUNT_LINK)
        self.wait_for_url(SIGNUP_URL)

    @allure.step("Нажать кнопку «Войти»")
    def click_signin(self):
        self.click(HeaderLocators.SIGNIN_LINK)

    @allure.step("Проверить видимость кнопки «Выход»")
    def is_logout_button_visible(self) -> bool:
        return self.is_element_visible(HeaderLocators.LOGOUT_LINK)

    @allure.step("Перейти на таб «Создать рецепт»")
    def go_to_create_recipe(self):
        self.click(HeaderLocators.CREATE_RECIPE_LINK)
