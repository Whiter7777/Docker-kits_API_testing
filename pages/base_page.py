from py_selenium_auto.forms.form import Form


class BasePage(Form):

    def is_page_displayed(self):
        return self.state.wait_for_displayed()
