from selenium.webdriver.common.by import By


class LoginPageLocators:
    PAGE_TITLE = (By.XPATH, "//h1[normalize-space()='Войти на сайт']")
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[name='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[name='password']")
    SUBMIT_BUTTON = (
        By.XPATH,
        "//form[.//input[@name='email']]//button[contains(.,'Войти')]",
    )
    LOGIN_FORM = (
        By.XPATH,
        "//h1[normalize-space()='Войти на сайт']/ancestor::form",
    )
