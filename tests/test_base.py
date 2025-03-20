from py_selenium_auto.browsers.browser_services import BrowserServices
from integration_template.configurations.configuration import Configuration
from integration_template.api.url_builder import UrlBuilder
from integration_template.utilities.settings_utils import SettingsUtils


class TestBase:
    def go_to_start_page(self):
        BrowserServices.Instance.browser.go_to(UrlBuilder.get_start_url(
            Configuration.get_config_data().startUrl,
            SettingsUtils.get_login(),
            SettingsUtils.get_password()))
        BrowserServices.Instance.browser.wait_for_page_to_load()
