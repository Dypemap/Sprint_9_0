from selenium.webdriver.common.by import By


class HeaderLocators:
    CREATE_ACCOUNT_LINK = (
        By.XPATH,
        "//a[normalize-space()='Создать аккаунт']",
    )
    SIGNIN_LINK = (By.XPATH, "//a[normalize-space()='Войти']")
    LOGOUT_LINK = (By.XPATH, "//a[normalize-space()='Выход']")
    CREATE_RECIPE_LINK = (
        By.XPATH,
        "//a[normalize-space()='Создать рецепт']",
    )
    RECIPES_LINK = (By.XPATH, "//a[normalize-space()='Рецепты']")
