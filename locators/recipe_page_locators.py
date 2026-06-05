from selenium.webdriver.common.by import By


class RecipePageLocators:
    RECIPE_CARD = (By.CSS_SELECTOR, "[class*='single-card']")

    @staticmethod
    def recipe_title(recipe_name: str) -> tuple:
        return (
            By.XPATH,
            f"//*[contains(@class,'single-card__title')]"
            f"[normalize-space()='{recipe_name}']",
        )
