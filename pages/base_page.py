"""Acciones comunes a todas las páginas (esperas explícitas y logging)."""
import logging

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils.config import TIMEOUT


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, TIMEOUT)
        self.log = logging.getLogger(type(self).__name__)

    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator):
        return self.wait.until(EC.visibility_of_all_elements_located(locator))

    def click(self, locator):
        self.log.info("Clic en %s", locator[1])
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type(self, locator, text):
        self.log.info("Escribir en %s", locator[1])
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def text_of(self, locator):
        return self.find(locator).text

    def wait_for_url(self, fragment):
        self.wait.until(EC.url_contains(fragment))
