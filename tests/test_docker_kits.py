import allure
from http import HTTPStatus
from integration_template.api.builder import Builder
from integration_template.api.routes import Routes
from integration_template.configurations.test_manager import TestManager
from tests.test_base import TestBase
from integration_template.assertions.assertion_base import AssertionBase
from py_selenium_auto.browsers.browser_services import BrowserServices
from pages.projects_page import ProjectsPage
from pages.add_project_page import AddProjectPage
from pages.nexage_project_page import NexageProjectPage
from pages.added_project_page import AddedProjectPage
from pages.testinfo_page import TestInfoPage
from pages.img_page import IMGPage
from integration_template.utilities.file_utils import FileUtils
from integration_template.utilities.image_utils import ImageUtils
from integration_template.utilities.random_data_utils import RandomDataUtils


class TestDockerKitsBench(TestBase):
    def test_docker_kits(self, client):
        with allure.step("Get API Token"):
            variant = TestManager().get_test_data().variant
            token_response = Builder().get_token(client, Routes.TOKEN, variant)
            AssertionBase().assert_status_code(token_response, HTTPStatus.OK)
            token = token_response.text

        with allure.step("Go to main page and log in"):
            self.go_to_start_page()
            projects_page = ProjectsPage()
            assert projects_page.is_page_displayed()

        with allure.step("Pass cookie"):
            driver = BrowserServices.Instance.browser.driver
            cookie_name = TestManager().get_test_data().cookie_name
            driver.add_cookie({'name': cookie_name, 'value': token})
            BrowserServices.Instance.browser.refresh()
            footer = TestManager.get_test_data().footer
            assert projects_page.get_footer_text() == footer.format(variant)

        with allure.step("Go to main Nexage page"):
            projects_page.click_nexage_project_button()
            nexage_project_page = NexageProjectPage()
            assert nexage_project_page.is_page_displayed()

        with allure.step("Get list of tests"):
            project_id = TestManager().get_test_data().project_id
            list_of_tests_response = Builder().get_list_of_tests_json(client, Routes.JSON_LIST, project_id)
            AssertionBase().assert_status_code(token_response, HTTPStatus.OK)
            list_of_tests = list_of_tests_response.json()

        with allure.step("Comparison of test list"):
            assert set(nexage_project_page.get_test_methods()).issubset([i['method'] for i in list_of_tests])
            assert nexage_project_page.get_latest_start_times() == sorted(nexage_project_page.get_latest_start_times(),
                                                                          reverse=True)
        with allure.step("Add new project"):
            BrowserServices.Instance.browser.go_back()
            assert projects_page.is_page_displayed()

            projects_page.click_add_project_button()
            add_project_page = AddProjectPage()
            BrowserServices.Instance.browser.tabs.switch_to_last_tab()
            assert add_project_page.is_page_displayed()

            project_name = TestManager().get_test_data().project_name
            add_project_page.enter_project_name(project_name)
            add_project_page.click_save_project_button()
            alert_message = TestManager().get_test_data().alert_message
            assert add_project_page.get_alert_message_text() == alert_message.format(project_name)

            BrowserServices.Instance.browser.tabs.switch_to_first_tab(close_current=True)
            assert projects_page.is_add_project_page_closed()

            BrowserServices.Instance.browser.refresh()
            assert projects_page.is_added_project_in_table(project_name)

        with allure.step("Add new test"):
            added_project_page = AddedProjectPage()
            projects_page.click_added_project_button()
            assert added_project_page.is_page_displayed()

            sid = TestManager.get_test_data().SID
            test_name = TestManager.get_test_data().test.testName
            method_name = TestManager.get_test_data().test.methodName
            env = TestManager.get_test_data().env
            new_test_response = Builder().create_new_test(
                client, Routes.NEW_TEST, sid, project_name, test_name, method_name, env)
            AssertionBase.assert_status_code(new_test_response, HTTPStatus.OK)
            test_id = new_test_response.text

        with allure.step("Add logs"):
            random_log_text = RandomDataUtils().get_random_text(
                TestManager().get_test_data().letters_quant_in_range, TestManager().get_test_data().words_num)

            data_key = TestManager().get_test_data().data_name
            log_data = {data_key: random_log_text}
            log_response = Builder().add_logs(client, Routes.ADD_LOGS, test_id, log_data)
            AssertionBase().assert_status_code(log_response, HTTPStatus.OK)

        with allure.step("Add attachment"):
            img_file_name = TestManager().get_test_data().img_file_name
            added_project_page.get_page_screenshot(img_file_name)
            img_encode64 = FileUtils().encode_in_base_64(img_file_name)
            img_content_type = TestManager().get_test_data().content_type_img
            data_key = TestManager().get_test_data().data_name
            headers_key = TestManager().get_test_data().content_type_name
            data_img = {data_key: img_encode64,
                        headers_key: img_content_type}
            img_response = Builder().add_attachment(client, Routes.ADD_ATTACH, test_id, data_img)
            AssertionBase().assert_status_code(img_response, HTTPStatus.OK)
            assert added_project_page.is_added_test_in_table(test_name)

        with allure.step("Go to Testinfo Page"):
            added_project_page.click_added_test_button()
            testinfo_page = TestInfoPage(test_name)
            assert testinfo_page.is_page_displayed()

        with allure.step("Comparison of log text"):
            assert testinfo_page.get_log_text() == random_log_text

        with allure.step("Open Img attachment file"):
            testinfo_page.open_img_tab()
            assert testinfo_page.is_page_displayed()
            BrowserServices.Instance.browser.tabs.switch_to_last_tab()
            img_page = IMGPage()
            assert img_page.is_page_displayed()

        with allure.step("Comparison images"):
            file_name_comparison = TestManager().get_test_data().file_name_comparison
            img_page.get_screenshot(file_name_comparison)
            assert ImageUtils.get_image_comparison_by_hash(TestManager().get_test_data().size,
                                                           TestManager().get_test_data().max_val,
                                                           TestManager().get_test_data().bit_range,
                                                           img_file_name, file_name_comparison)
