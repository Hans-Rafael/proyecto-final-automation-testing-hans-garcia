"""Fixtures de UI y captura automática de pantalla cuando una prueba falla."""
import logging
import re
from datetime import datetime

import allure
import pytest
import pytest_html

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.config import SCREENSHOTS_DIR
from utils.data_loader import load_json
from utils.driver_factory import create_driver

log = logging.getLogger("conftest")


@pytest.fixture
def driver():
    """Un navegador nuevo por test: garantiza la independencia entre pruebas."""
    browser = create_driver()
    yield browser
    browser.quit()


@pytest.fixture
def inventory_page(driver):
    """Precondición: sesión iniciada con un usuario válido."""
    user = load_json("users.json")["valid_user"]
    LoginPage(driver).open().login(user["username"], user["password"])
    page = InventoryPage(driver)
    page.wait_for_url("inventory.html")
    return page


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    browser = item.funcargs.get("driver")
    if report.when not in ("setup", "call") or not report.failed or browser is None:
        return

    SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    test_name = re.sub(r"[^\w-]+", "_", item.name).strip("_")
    path = SCREENSHOTS_DIR / f"{test_name}_{timestamp}.png"
    try:
        browser.save_screenshot(str(path))
        allure.attach.file(str(path), name=path.name, attachment_type=allure.attachment_type.PNG)
        extras = getattr(report, "extras", [])
        extras.append(pytest_html.extras.png(browser.get_screenshot_as_base64(), name=path.name))
        report.extras = extras
        log.error("Test fallido: %s. Captura guardada en %s", item.name, path)
    except Exception:  # la captura nunca debe ocultar el error original
        log.exception("No se pudo capturar la pantalla de %s", item.name)
