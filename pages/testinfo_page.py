from pages.base_page import BasePage
from py_selenium_auto_core.locator.locator import Locator
from selenium.webdriver.common.by import By
from pages.forms.img_form import IMGForm


class TestInfoPage(BasePage):
    def __init__(self, test_name):
        super().__init__(Locator(By.XPATH, f"//*[contains(text(),'{test_name}')]"),
                         "Test Info Page")
        self.__img_attachment_button = self._element_factory.get_button(
            Locator(By.XPATH, "//*[@class='thumbnail']"), "Img Attachment")
        self.__logs = self._element_factory.get_text_box(
            Locator(By.XPATH, "//*[text()='Logs']/following-sibling::*//td"), "Logs")
        self.__img_form = IMGForm()

    @property
    def img_form(self):
        return self.__img_form

    def get_log_text(self):
        return self.__logs.text

    def right_click_img_attach(self):
        self.__img_attachment_button.mouse_actions.right_click()
