from py_selenium_auto.forms.form import Form
from py_selenium_auto_core.locator.locator import Locator
from selenium.webdriver.common.by import By


class AddProjectPage(Form):
    def __init__(self):
        super().__init__(Locator(By.ID, 'addProjectForm'), "Add Project Form")
        self.project_name_input = self._element_factory.get_text_box(Locator(By.ID, 'projectName'),
                                                                     "Project Name Input")
        self.save_project_button = self._element_factory.get_button(Locator(By.XPATH, "//*[@class='btn btn-primary']"),
                                                                    "Save Project Button")
        self.alert_message = self._element_factory.get_text_box(Locator(By.XPATH, "//*[@class='alert alert-success']"),
                                                                "Alert Message")

    def is_page_displayed(self):
        return self.state.wait_for_displayed()

    def enter_project_name(self, project_name):
        self.project_name_input.type(project_name)

    def click_save_project_button(self):
        self.save_project_button.click()

    def get_alert_message_text(self):
        self.alert_message.state.wait_for_displayed()
        return self.alert_message.text
