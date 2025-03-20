from pages.base_page import BasePage
from py_selenium_auto_core.locator.locator import Locator
from selenium.webdriver.common.by import By


class ProjectsPage(BasePage):
    def __get_project_button(self, project_name):
        return self._element_factory.get_button(Locator(By.XPATH, f"//*[text()='{project_name}']"), "Project")

    def __init__(self):
        super().__init__(Locator(By.XPATH, "//*[contains(text(), 'Available projects')]"), "Project Page")
        self.__add_project_button = self._element_factory.get_button(Locator(
            By.XPATH, "//*[contains(@class, 'pull-right')]"), "Add Project")
        self.__nexage_project_button = self._element_factory.get_button(Locator(
            By.XPATH, "//*[text()='Nexage']"), "Nexage Project")
        self.__add_project_label = self._element_factory.get_text_box(
            Locator(By.ID, 'addProjectForm'), "Add Project")
        self.__footer = self._element_factory.get_text_box(Locator(
            By.XPATH, "//*[contains(@class, 'footer-text')]//span"), "Footer")

    def get_footer_text(self):
        return self.__footer.text

    def click_nexage_project_button(self):
        self.__nexage_project_button.click()

    def click_add_project_button(self):
        self.__add_project_button.click()

    def is_add_project_page_closed(self):
        return self.__add_project_label.state.wait_for_not_displayed()

    def is_project_in_table(self, project_name):
        return self.__get_project_button(project_name).state.is_displayed()

    def click_project_button(self, project_name):
        self.__get_project_button(project_name).click()
