from py_selenium_auto.forms.form import Form
from py_selenium_auto_core.locator.locator import Locator
from selenium.webdriver.common.by import By
from py_selenium_auto.browsers.browser_services import BrowserServices


class IMGPage(Form):
    def __init__(self):
        super().__init__(Locator(By.XPATH, "//img[@style]"), "IMG Page")

    def is_page_displayed(self):
        return self.state.wait_for_displayed()

    def get_screenshot(self, file_name):
        driver = BrowserServices.Instance.browser.driver
        return driver.get_screenshot_as_file(file_name)
