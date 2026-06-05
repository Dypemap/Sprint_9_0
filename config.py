from pathlib import Path

APP_DIR = Path(__file__).parent

BASE_URL = "https://foodgram-frontend-1.foodgram.education-services.ru"
SIGNIN_URL = f"{BASE_URL}/signin"
SIGNUP_URL = f"{BASE_URL}/signup"
RECIPES_URL = f"{BASE_URL}/recipes"
CREATE_RECIPE_URL = f"{BASE_URL}/recipes/create"

SELENOID_URL = "http://selenoid:4444/wd/hub"
BROWSER_VERSION = "128.0"

DEFAULT_TIMEOUT = 20
