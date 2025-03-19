from py_selenium_auto.browsers.browser_services import BrowserServices
from integration_template.configurations.configuration import Configuration
from integration_template.api.builder import Builder
from integration_template.utilities.login_and_password_utils import LoginPasswordUtils


class TestBase:
    def go_to_start_page(self):
        BrowserServices.Instance.browser.go_to(Builder.get_start_url(
            Configuration.get_config_data().startUrl,
            LoginPasswordUtils().get_login_and_password()["login"],
            LoginPasswordUtils().get_login_and_password()["password"]))
        BrowserServices.Instance.browser.wait_for_page_to_load()
