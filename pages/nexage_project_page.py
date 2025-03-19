from py_selenium_auto.forms.form import Form
from py_selenium_auto_core.locator.locator import Locator
from selenium.webdriver.common.by import By
from py_selenium_auto.elements.text_box import TextBox


class NexageProjectPage(Form):
    def __init__(self):
        super().__init__(Locator(By.XPATH, "//*[@class='breadcrumb']//*[contains(text(),'Nexage')]"),
                         "Nexage Project Page")
        self.add_test_button = self._element_factory.get_button(Locator(
            By.CLASS_NAME, "btn btn-xs btn-primary pull-right"), "Add Test Button")

    def is_page_displayed(self):
        return self.state.wait_for_displayed()

    def get_test_methods(self):
        test_methods_list = self._element_factory.find_elements(
            TextBox, Locator(By.XPATH, "//*[@class='table']//tr[*]//td[text()][1]"), "Test Methods List")
        return [i.text for i in test_methods_list]

    def get_latest_start_times(self):
        latest_start_times_list = self._element_factory.find_elements(
            TextBox, Locator(By.XPATH, "//*[@class='table']//tr[*]//td[text()][3]"), "Latest Start Times List")
        return [i.text for i in latest_start_times_list]
