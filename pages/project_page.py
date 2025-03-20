from pages.base_page import BasePage
from py_selenium_auto_core.locator.locator import Locator
from selenium.webdriver.common.by import By
from py_selenium_auto.elements.text_box import TextBox


class ProjectPage(BasePage):
    def __get_added_test_button(self, test_name):
        return self._element_factory.get_button(Locator(
            By.XPATH, f"//*[text()='{test_name}']"), "Added Test")

    def __init__(self):
        super().__init__(Locator(By.XPATH, "//*[@data-target='#addTest']"), "Project Page")

    def is_added_test_in_table(self, test_name):
        return self.__get_added_test_button(test_name).state.wait_for_displayed()

    def click_added_test_button(self, test_name):
        self.__get_added_test_button(test_name).click()

    def get_test_methods(self):
        test_methods_list = self._element_factory.find_elements(
            TextBox, Locator(By.XPATH, "//*[@class='table']//tr[*]//td[text()][1]"), "Test Methods List")
        return [i.text for i in test_methods_list]

    def get_latest_start_times(self):
        latest_start_times_list = self._element_factory.find_elements(
            TextBox, Locator(By.XPATH, "//*[@class='table']//tr[*]//td[text()][3]"), "Latest Start Times List")
        return [i.text for i in latest_start_times_list]
