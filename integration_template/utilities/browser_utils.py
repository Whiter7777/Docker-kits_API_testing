from py_selenium_auto.browsers.browser_services import BrowserServices


class BrowserUtils:
    @staticmethod
    def get_page_screenshot_in_file(file_name):
        return BrowserServices.Instance.browser.driver.get_screenshot_as_file(file_name)

    @staticmethod
    def get_page_refresh():
        return BrowserServices.Instance.browser.refresh()

    @staticmethod
    def add_cookie_in_page(name, value):
        return BrowserServices.Instance.browser.driver.add_cookie({'name': name, 'value': value})

    @staticmethod
    def get_go_back_to_page():
        return BrowserServices.Instance.browser.go_back()

    @staticmethod
    def get_switch_to_last_tab():
        return BrowserServices.Instance.browser.tabs.switch_to_last_tab()

    @staticmethod
    def get_switch_to_first_tab():
        return BrowserServices.Instance.browser.tabs.switch_to_first_tab(close_current=True)
