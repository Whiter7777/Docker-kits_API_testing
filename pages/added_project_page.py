from py_selenium_auto.forms.form import Form
from py_selenium_auto_core.locator.locator import Locator
from selenium.webdriver.common.by import By
from py_selenium_auto.browsers.browser_services import BrowserServices


class AddedProjectPage(Form):
    def __init__(self):
        super().__init__(Locator(By.XPATH, "//*[@data-target='#addTest']"), "Added Project Page")

    def is_page_displayed(self):
        return self.state.wait_for_displayed()

    def get_page_screenshot(self, file_name):
        driver = BrowserServices.Instance.browser.driver
        return driver.get_screenshot_as_file(file_name)

    def is_added_test_in_table(self, test_name):
        self.added_test_button = self._element_factory.get_button(Locator(
            By.XPATH, f"//*[text()='{test_name}']"), "Added Test Button")
        return self.added_test_button.state.wait_for_displayed()

    def click_added_test_button(self):
        self.added_test_button.click()
