import allure

from config import CREATE_RECIPE_URL
from locators.create_recipe_page_locators import CreateRecipePageLocators
from pages.base_page import BasePage


class CreateRecipePage(BasePage):
    @allure.step("Открыть страницу создания рецепта")
    def open(self):
        self.open_url(CREATE_RECIPE_URL)

    @allure.step("Заполнить название рецепта")
    def fill_recipe_name(self, recipe_name: str):
        self.fill(CreateRecipePageLocators.RECIPE_NAME_INPUT, recipe_name)

    @allure.step("Выбрать тег рецепта")
    def select_tag(self, tag_name: str):
        self.click(CreateRecipePageLocators.tag_checkbox(tag_name))

    @allure.step("Добавить ингредиент из списка")
    def add_ingredient(self, ingredient_name: str, amount: str):
        self.fill(
            CreateRecipePageLocators.INGREDIENT_NAME_INPUT,
            ingredient_name,
        )
        self.click(
            CreateRecipePageLocators.ingredient_suggestion(ingredient_name)
        )
        self.fill(CreateRecipePageLocators.INGREDIENT_AMOUNT_INPUT, amount)
        self.click(CreateRecipePageLocators.ADD_INGREDIENT_BUTTON)

    @allure.step("Заполнить время приготовления")
    def fill_cooking_time(self, cooking_time: str):
        self.fill(CreateRecipePageLocators.COOKING_TIME_INPUT, cooking_time)

    @allure.step("Заполнить описание рецепта")
    def fill_description(self, description: str):
        self.fill(CreateRecipePageLocators.DESCRIPTION_TEXTAREA, description)

    @allure.step("Загрузить фото рецепта")
    def upload_recipe_image(self, image_path: str):
        self.upload_file(CreateRecipePageLocators.FILE_INPUT, image_path)

    @allure.step("Нажать кнопку «Создать рецепт»")
    def submit_recipe(self):
        self.wait_until_enabled(CreateRecipePageLocators.SUBMIT_BUTTON)
        self.click(CreateRecipePageLocators.SUBMIT_BUTTON)

    @allure.step("Создать рецепт")
    def create_recipe(
        self,
        recipe_name: str,
        tag_name: str,
        ingredient_name: str,
        ingredient_amount: str,
        cooking_time: str,
        description: str,
        image_path: str,
    ):
        self.fill_recipe_name(recipe_name)
        self.select_tag(tag_name)
        self.add_ingredient(ingredient_name, ingredient_amount)
        self.fill_cooking_time(cooking_time)
        self.fill_description(description)
        self.upload_recipe_image(image_path)
        self.submit_recipe()
