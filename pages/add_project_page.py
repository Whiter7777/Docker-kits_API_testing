from pages.base_page import BasePage
from py_selenium_auto_core.locator.locator import Locator
from selenium.webdriver.common.by import By


class AddProjectPage(BasePage):
    def __init__(self):
        super().__init__(Locator(By.ID, 'addProjectForm'), "Add Project Form")
        self.__project_name_input = self._element_factory.get_text_box(
            Locator(By.ID, 'projectName'), "Project Name")
        self.__save_project_button = self._element_factory.get_button(
            Locator(By.XPATH, "//*[@class='btn btn-primary']"), "Save Project")
        self.__alert_message = self._element_factory.get_text_box(
            Locator(By.XPATH, "//*[@class='alert alert-success']"), "Alert Message")

    def enter_project_name(self, project_name):
        self.__project_name_input.type(project_name)

    def click_save_project_button(self):
        self.__save_project_button.click()

    def get_alert_message_text(self):
        self.__alert_message.state.wait_for_displayed()
        return self.__alert_message.text
