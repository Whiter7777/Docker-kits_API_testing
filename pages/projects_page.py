from py_selenium_auto.forms.form import Form
from py_selenium_auto_core.locator.locator import Locator
from selenium.webdriver.common.by import By


class ProjectsPage(Form):
    def __init__(self):
        super().__init__(Locator(By.XPATH, "//*[contains(text(), 'Available projects')]"), "Project Page")
        self.add_project_button = self._element_factory.get_button(Locator(
            By.XPATH, "//*[contains(@class, 'pull-right')]"), "Add Project Button")
        self.nexage_project_button = self._element_factory.get_button(Locator(
            By.XPATH, "//*[text()='Nexage']"), "Nexage Project Button")
        self.add_project_label = self._element_factory.get_text_box(Locator(By.ID, 'addProjectForm'),
                                                                    "Add Project Label")
        self.footer = self._element_factory.get_text_box(Locator(
            By.XPATH, "//*[contains(@class, 'footer-text')]//span"), "Footer")

    def is_page_displayed(self):
        return self.state.wait_for_displayed()

    def get_footer_text(self):
        return self.footer.text

    def click_nexage_project_button(self):
        if self.nexage_project_button.state.is_enabled():
            self.nexage_project_button.click()

    def click_add_project_button(self):
        if self.add_project_button.state.is_enabled():
            self.add_project_button.click()

    def is_add_project_page_closed(self):
        return self.add_project_label.state.wait_for_not_displayed()

    def is_added_project_in_table(self, project_name):
        self.added_project_button = self._element_factory.get_button(Locator(
            By.XPATH, f"//*[text()='{project_name}']"), "Added Project Button")
        return self.added_project_button.state.is_displayed()

    def click_added_project_button(self):
        self.added_project_button.click()
