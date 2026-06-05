import allure

from locators.recipe_page_locators import RecipePageLocators
from pages.base_page import BasePage


class RecipePage(BasePage):
    @allure.step("Проверить видимость карточки рецепта")
    def is_recipe_card_visible(self) -> bool:
        return self.is_element_visible(RecipePageLocators.RECIPE_CARD)

    @allure.step("Проверить видимость названия рецепта")
    def is_recipe_title_visible(self, recipe_name: str) -> bool:
        return self.is_element_visible(
            RecipePageLocators.recipe_title(recipe_name)
        )
