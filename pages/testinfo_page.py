from py_selenium_auto.forms.form import Form
from py_selenium_auto_core.locator.locator import Locator
from selenium.webdriver.common.by import By
from py_selenium_auto.browsers.browser_services import BrowserServices
from selenium.webdriver.common.action_chains import ActionChains
import win32com.client as comclt


class TestInfoPage(Form):
    def __init__(self, test_name):
        super().__init__(Locator(By.XPATH, f"//*[@class='breadcrumb']//*[contains(text(),'{test_name}')]"),
                         "Test Info Page")
        self.img_attachment_button = self._element_factory.get_button(Locator(By.XPATH, "//*[@class='thumbnail']"),
                                                                      "Img Attachment Button")
        self.logs = self._element_factory.get_text_box(Locator(By.XPATH, "//*[text()='Logs']/following-sibling::*//td"),
                                                       "Logs")

    def is_page_displayed(self):
        return self.state.wait_for_displayed()

    def get_log_text(self):
        return self.logs.text

    def open_img_tab(self):
        wsh = comclt.Dispatch("WScript.Shell")
        driver = BrowserServices.Instance.browser.driver
        img = driver.find_element(By.XPATH, self.img_attachment_button.locator.value)
        ActionChains(driver).move_to_element(img).context_click().perform()
        wsh.SendKeys("{ENTER}")
        wsh.SendKeys("{ENTER}")
