from selenium.webdriver.common.by import By


class MainPageLocators:
    RECIPE_CARDS = (By.CSS_SELECTOR, "[class*='card__title']")
