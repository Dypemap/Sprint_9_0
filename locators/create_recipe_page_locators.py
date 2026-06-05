from selenium.webdriver.common.by import By


class CreateRecipePageLocators:
    RECIPE_NAME_INPUT = (
        By.XPATH,
        "//div[normalize-space()='Название рецепта']"
        "/following-sibling::input",
    )
    @staticmethod
    def tag_checkbox(tag_name: str) -> tuple:
        return (
            By.XPATH,
            "//div[contains(@class,'checkbox-container')]"
            f"[.//span[normalize-space()='{tag_name}']]",
        )
    INGREDIENT_NAME_INPUT = (
        By.XPATH,
        "//div[normalize-space()='Ингредиенты']"
        "/following-sibling::input",
    )
    INGREDIENT_AMOUNT_INPUT = (
        By.CSS_SELECTOR,
        "[class*='ingredientsAmountValue']",
    )
    @staticmethod
    def ingredient_suggestion(ingredient_name: str) -> tuple:
        return (
            By.XPATH,
            "//div[contains(@class,'ingredientsNameInput')]"
            "/following::div[contains(@class,'container')]"
            f"//div[normalize-space()='{ingredient_name}']",
        )
    ADD_INGREDIENT_BUTTON = (
        By.XPATH,
        "//div[contains(@class,'ingredientAdd')]"
        "[normalize-space()='Добавить ингредиент']",
    )
    COOKING_TIME_INPUT = (
        By.XPATH,
        "//div[normalize-space()='Время приготовления']"
        "/following-sibling::input",
    )
    DESCRIPTION_TEXTAREA = (
        By.XPATH,
        "//div[normalize-space()='Описание рецепта']"
        "/following-sibling::textarea",
    )
    FILE_INPUT = (By.CSS_SELECTOR, "input[type='file']")
    SUBMIT_BUTTON = (
        By.XPATH,
        "//button[contains(@class,'button') and contains(.,'Создать рецепт')]",
    )
