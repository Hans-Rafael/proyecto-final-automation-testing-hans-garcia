from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.base_page import BasePage


class InventoryPage(BasePage):
    TITLE = (By.CLASS_NAME, "title")
    ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    ITEM_PRICES = (By.CLASS_NAME, "inventory_item_price")
    SORT = (By.CLASS_NAME, "product_sort_container")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    def title(self):
        return self.text_of(self.TITLE)

    def product_names(self):
        return [item.text for item in self.find_all(self.ITEM_NAMES)]

    def product_prices(self):
        return [float(item.text.lstrip("$")) for item in self.find_all(self.ITEM_PRICES)]

    def sort_by(self, value):
        """Ordena el catálogo: az, za, lohi o hilo."""
        self.log.info("Ordenar productos por '%s'", value)
        Select(self.find(self.SORT)).select_by_value(value)

    def add_to_cart(self, product_name):
        button = (By.XPATH, f"//div[@data-test='inventory-item'][.//div[text()='{product_name}']]//button")
        self.click(button)

    def cart_count(self):
        return int(self.text_of(self.CART_BADGE))

    def go_to_cart(self):
        self.click(self.CART_LINK)
        self.wait_for_url("cart.html")

    def logout(self):
        self.click(self.MENU_BUTTON)
        self.click(self.LOGOUT_LINK)
