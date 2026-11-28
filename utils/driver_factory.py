"""Creación del WebDriver. Selenium Manager descarga el driver automáticamente."""
import os

from selenium import webdriver

from utils.config import HEADLESS


def create_driver():
    # Ignora un chromedriver desactualizado en el PATH y usa el compatible con el Chrome instalado.
    os.environ.setdefault("SE_SKIP_DRIVER_IN_PATH", "true")
    options = webdriver.ChromeOptions()
    if HEADLESS:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    # Evita los avisos de "contraseña filtrada" de Chrome, que bloquean los clics.
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })
    return webdriver.Chrome(options=options)
