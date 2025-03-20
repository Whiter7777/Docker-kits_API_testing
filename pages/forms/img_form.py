from pages.base_page import BasePage
from py_selenium_auto_core.locator.locator import Locator
from selenium.webdriver.common.by import By


class IMGForm(BasePage):
    def __init__(self):
        super().__init__(Locator(By.XPATH, "//img[@style]"), "IMG Form")
