import allure

from data.test_data import generate_recipe_data
from pages.create_recipe_page import CreateRecipePage
from pages.header_page import HeaderPage
from pages.recipe_page import RecipePage


@allure.feature("Создание рецепта")
class TestCreateRecipe:
    @allure.title("Создание рецепта и отображение карточки")
    def test_create_recipe_displays_recipe_card(self, driver, authorized_user):
        recipe = generate_recipe_data()
        header_page = HeaderPage(driver)
        create_recipe_page = CreateRecipePage(driver)
        recipe_page = RecipePage(driver)

        header_page.go_to_create_recipe()
        create_recipe_page.create_recipe(
            recipe_name=recipe.name,
            tag_name=recipe.tag,
            ingredient_name=recipe.ingredient_name,
            ingredient_amount=recipe.ingredient_amount,
            cooking_time=recipe.cooking_time,
            description=recipe.description,
            image_path=recipe.image_path,
        )

        assert recipe_page.is_recipe_card_visible()
        assert recipe_page.is_recipe_title_visible(recipe.name)
