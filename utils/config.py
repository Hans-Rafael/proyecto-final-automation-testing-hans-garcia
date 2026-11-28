"""Configuración central del framework. Cada valor puede sobrescribirse por variable de entorno."""
import os
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"
SCREENSHOTS_DIR = ROOT_DIR / "reports" / "screenshots"

UI_BASE_URL = os.getenv("UI_BASE_URL", "https://www.saucedemo.com")
API_BASE_URL = os.getenv("API_BASE_URL", "https://jsonplaceholder.typicode.com")
BOOKER_BASE_URL = os.getenv("BOOKER_BASE_URL", "https://restful-booker.herokuapp.com")
HEADLESS = os.getenv("HEADLESS", "true").lower() == "true"
TIMEOUT = int(os.getenv("TIMEOUT", "10"))
