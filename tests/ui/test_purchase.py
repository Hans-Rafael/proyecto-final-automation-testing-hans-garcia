import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.data_loader import load_json

pytestmark = pytest.mark.ui

DATA = load_json("checkout.json")


def test_add_products_to_cart(driver, inventory_page):
    for product in DATA["products"]:
        inventory_page.add_to_cart(product)
    assert inventory_page.cart_count() == len(DATA["products"])

    inventory_page.go_to_cart()
    assert CartPage(driver).product_names() == DATA["products"]


def test_complete_checkout(driver, inventory_page):
    """Flujo completo: login, carrito, datos del comprador y confirmación."""
    inventory_page.add_to_cart(DATA["products"][0])
    inventory_page.go_to_cart()
    CartPage(driver).checkout()

    checkout = CheckoutPage(driver)
    checkout.fill_information(**DATA["customer"])
    checkout.finish()
    assert checkout.confirmation_message() == "Thank you for your order!"


def test_checkout_requires_first_name(driver, inventory_page):
    inventory_page.add_to_cart(DATA["products"][0])
    inventory_page.go_to_cart()
    CartPage(driver).checkout()

    checkout = CheckoutPage(driver)
    checkout.fill_information(**{**DATA["customer"], "first_name": ""})
    assert "First Name is required" in checkout.error_message()
