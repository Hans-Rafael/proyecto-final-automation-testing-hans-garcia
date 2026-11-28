import pytest

from pages.login_page import LoginPage
from utils.data_loader import load_csv

pytestmark = pytest.mark.ui

INVALID_LOGINS = load_csv("invalid_logins.csv")


def test_successful_login(inventory_page):
    assert inventory_page.title() == "Products"


@pytest.mark.parametrize("data", INVALID_LOGINS, ids=[row["case"] for row in INVALID_LOGINS])
def test_invalid_login_shows_error(driver, data):
    """Escenario negativo parametrizado desde CSV."""
    page = LoginPage(driver).open()
    page.login(data["username"], data["password"])
    assert data["expected_error"] in page.error_message()
    assert "inventory.html" not in driver.current_url


def test_logout(driver, inventory_page):
    inventory_page.logout()
    assert driver.find_element(*LoginPage.LOGIN_BUTTON).is_displayed()
