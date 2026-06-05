import allure
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

from config import DEFAULT_TIMEOUT


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @property
    def current_url(self) -> str:
        return self.driver.current_url

    @allure.step("Открыть URL: {url}")
    def open_url(self, url: str):
        self.driver.get(url)

    @allure.step("Дождаться видимости элемента")
    def wait_until_visible(self, locator, timeout=DEFAULT_TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step("Дождаться кликабельности элемента")
    def wait_until_clickable(self, locator, timeout=DEFAULT_TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )

    @allure.step("Кликнуть по элементу")
    def click(self, locator, timeout=DEFAULT_TIMEOUT):
        element = self.wait_until_visible(locator, timeout)
        element.click()

    @allure.step("Ввести текст в поле")
    def fill(self, locator, text: str, timeout=DEFAULT_TIMEOUT):
        for _ in range(3):
            try:
                element = self.wait_until_visible(locator, timeout)
                element.click()
                element.clear()
                element.send_keys(text)
                return
            except StaleElementReferenceException:
                continue
        element = self.wait_until_visible(locator, timeout)
        element.click()
        element.clear()
        element.send_keys(text)

    @allure.step("Дождаться активации элемента")
    def wait_until_enabled(self, locator, timeout=DEFAULT_TIMEOUT):
        def _is_enabled(driver):
            element = driver.find_element(*locator)
            return element if element.is_enabled() else False

        return WebDriverWait(self.driver, timeout).until(_is_enabled)

    @allure.step("Загрузить файл")
    def upload_file(self, locator, file_path: str, timeout=DEFAULT_TIMEOUT):
        element = self.wait_until_visible(locator, timeout)
        element.send_keys(file_path)

    @allure.step("Получить текст элемента")
    def get_text(self, locator, timeout=DEFAULT_TIMEOUT) -> str:
        return self.wait_until_visible(locator, timeout).text

    @allure.step("Проверить видимость элемента")
    def is_element_visible(self, locator, timeout=DEFAULT_TIMEOUT) -> bool:
        self.wait_until_visible(locator, timeout)
        return True

    @allure.step("Дождаться URL: {expected_url}")
    def wait_for_url(self, expected_url: str, timeout=DEFAULT_TIMEOUT):
        WebDriverWait(self.driver, timeout).until(
            EC.url_to_be(expected_url)
        )
