import allure

from config import RECIPES_URL
from pages.base_page import BasePage


class MainPage(BasePage):
    @allure.step("Дождаться перехода на главную страницу")
    def wait_for_main_page(self):
        self.wait_for_url(RECIPES_URL)
