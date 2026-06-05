from dataclasses import dataclass
from uuid import uuid4

from config import APP_DIR


@dataclass(frozen=True)
class UserData:
    first_name: str
    last_name: str
    username: str
    email: str
    password: str


@dataclass(frozen=True)
class RecipeData:
    name: str
    tag: str
    ingredient_name: str
    ingredient_amount: str
    cooking_time: str
    description: str
    image_path: str


PASSWORD = "TestPass123!"

RECIPE_TAG = "Завтрак"
RECIPE_INGREDIENT = "мука"
RECIPE_INGREDIENT_AMOUNT = "100"
RECIPE_COOKING_TIME = "30"
RECIPE_DESCRIPTION = "Тестовое описание рецепта для автотеста"
RECIPE_IMAGE_PATH = str(APP_DIR / "assets" / "recipe_image.jpg")


def generate_user_data() -> UserData:
    unique_id = uuid4().hex[:8]
    return UserData(
        first_name="Test",
        last_name="User",
        username=f"user_{unique_id}",
        email=f"user_{unique_id}@example.com",
        password=PASSWORD,
    )


def generate_recipe_data() -> RecipeData:
    unique_id = uuid4().hex[:8]
    return RecipeData(
        name=f"Тестовый рецепт {unique_id}",
        tag=RECIPE_TAG,
        ingredient_name=RECIPE_INGREDIENT,
        ingredient_amount=RECIPE_INGREDIENT_AMOUNT,
        cooking_time=RECIPE_COOKING_TIME,
        description=RECIPE_DESCRIPTION,
        image_path=RECIPE_IMAGE_PATH,
    )
