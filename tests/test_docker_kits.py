import allure
from http import HTTPStatus
from integration_template.api.url_builder import UrlBuilder
from integration_template.configurations.test_manager import TestManager
from tests.test_base import TestBase
from integration_template.assertions.assertion_base import AssertionBase
from pages.projects_page import ProjectsPage
from pages.add_project_page import AddProjectPage
from pages.project_page import ProjectPage
from pages.testinfo_page import TestInfoPage
from integration_template.utilities.file_utils import FileUtils
from integration_template.utilities.image_utils import ImageUtils
from integration_template.utilities.random_data_utils import RandomDataUtils
from integration_template.utilities.browser_utils import BrowserUtils
from integration_template.utilities.context_menu_utils import ContextMenuUtils


class TestDockerKitsBench(TestBase):

    def test_docker_kits(self, client, request):
        """Testing API and UI tools of the Docker-kits test bench"""

        with allure.step("Get API Token"):
            token_endpoint = TestManager().get_test_data().endpoints.token
            token_params = TestManager.get_test_data().params.variant
            variant = TestManager().get_test_data().variant
            token_response = UrlBuilder.get_api_url(client,
                                                    token_endpoint, params={token_params: variant})
            AssertionBase.assert_status_code(token_response, HTTPStatus.OK)
            token = token_response.text

        with allure.step("Go to main page and log in"):
            self.go_to_start_page()
            projects_page = ProjectsPage()
            assert projects_page.is_page_displayed(), "Страница проектов не открыта"

        with allure.step("Pass cookie"):
            cookie_name = TestManager().get_test_data().cookie_name
            BrowserUtils.add_cookie_in_page(cookie_name, token)
            BrowserUtils.get_page_refresh()
            footer = TestManager.get_test_data().footer
            assert projects_page.get_footer_text() == footer.format(variant), "В футере указан неверный номер вариантов"

        with allure.step("Go to main testing project page"):
            testing_project_name = TestManager().get_test_data().testing_project
            projects_page.is_project_in_table(testing_project_name)
            projects_page.click_project_button(testing_project_name)
            testing_project_page = ProjectPage()
            assert testing_project_page.is_page_displayed(), "Страница тестируемого проекта не открыта"

        with allure.step("Get list of tests"):
            json_list_endpoint = TestManager().get_test_data().endpoints.json_list
            json_list_params = TestManager.get_test_data().params.project_id
            project_id = TestManager().get_test_data().project_id
            list_of_tests_response = UrlBuilder.get_api_url(client,
                                                            json_list_endpoint, params={json_list_params: project_id})
            AssertionBase.assert_status_code(token_response, HTTPStatus.OK)
            list_of_tests = list_of_tests_response.json()

        with allure.step("Comparison of test list"):
            assert set(testing_project_page.get_test_methods()).issubset([i['method'] for i in list_of_tests]), "Тесты на первой странице не соотвтетвуют тем, которые вернул API"
            assert testing_project_page.get_latest_start_times() == sorted(
                testing_project_page.get_latest_start_times(), reverse=True), "Тесты на первой странице не отсортированы по дате убывания"

        with allure.step("Add new project"):
            BrowserUtils.get_go_back_to_page()
            assert projects_page.is_page_displayed(), "Страница проектов не открыта"

            projects_page.click_add_project_button()
            add_project_page = AddProjectPage()
            BrowserUtils.get_switch_to_last_tab()
            assert add_project_page.is_page_displayed(), "Страница добавления проектов не открыта"

            project_name = RandomDataUtils.get_random_data_postfix(TestManager().get_test_data().project_name)
            add_project_page.enter_project_name(project_name)
            add_project_page.click_save_project_button()
            alert_message = TestManager().get_test_data().alert_message
            assert add_project_page.get_alert_message_text() == alert_message.format(project_name), "Сообщение об успешном сохранении не появилось"

            BrowserUtils.get_switch_to_first_tab()
            assert projects_page.is_add_project_page_closed(), "Страница добавления проектов не закрылась"

            BrowserUtils.get_page_refresh()
            assert projects_page.is_project_in_table(project_name), "Проект не появился в списке"

        with allure.step("Add new test"):
            added_project_page = ProjectPage()
            projects_page.click_project_button(project_name)
            assert added_project_page.is_page_displayed(), "Страница созданного проекта не открыта"

            new_test_endpoint = TestManager().get_test_data().endpoints.new_test
            new_test_params = [TestManager().get_test_data().params.sid,
                               TestManager().get_test_data().params.project_name,
                               TestManager().get_test_data().params.test_name,
                               TestManager().get_test_data().params.method_name,
                               TestManager().get_test_data().params.env]

            sid = TestManager.get_test_data().SID
            test_name = self.test_docker_kits.__doc__
            method_name = request.node.name
            env = TestManager.get_test_data().env

            new_test_response = UrlBuilder.get_api_url(client, new_test_endpoint, params=dict(
                zip(new_test_params, [sid, project_name, test_name, method_name, env])))
            AssertionBase.assert_status_code(new_test_response, HTTPStatus.OK)
            test_id = new_test_response.text

        with allure.step("Add logs"):
            random_log_text = RandomDataUtils.get_random_text(
                TestManager().get_test_data().letters_quant_in_range, TestManager().get_test_data().words_num)

            data_key = TestManager().get_test_data().data_name
            log_data = {data_key: random_log_text}
            add_log_endpoint = TestManager().get_test_data().endpoints.add_logs
            add_params = TestManager().get_test_data().params.test_id
            log_response = UrlBuilder.get_api_url(client,
                                                  add_log_endpoint, params={add_params: test_id}, data=log_data)
            AssertionBase.assert_status_code(log_response, HTTPStatus.OK)

        with allure.step("Add attachment"):
            img_file_name = TestManager().get_test_data().img_file_name
            BrowserUtils.get_page_screenshot_in_file(img_file_name)
            img_encode64 = FileUtils.encode_in_base_64(img_file_name)
            img_content_type = TestManager().get_test_data().content_type_img
            data_key = TestManager().get_test_data().data_name
            headers_key = TestManager().get_test_data().content_type_name
            data_img = {data_key: img_encode64,
                        headers_key: img_content_type}
            add_attach_endpoint = TestManager().get_test_data().endpoints.add_attach
            img_response = UrlBuilder.get_api_url(client,
                                                  add_attach_endpoint, params={add_params: test_id}, json=data_img)
            AssertionBase.assert_status_code(img_response, HTTPStatus.OK)
            assert added_project_page.is_added_test_in_table(test_name), "Созданный тест не отобразился на странице"

        with allure.step("Go to Testinfo Page"):
            added_project_page.click_added_test_button(test_name)
            testinfo_page = TestInfoPage(test_name)
            assert testinfo_page.is_page_displayed(), "Страница созданного теста не открыта"

        with allure.step("Comparison of log text"):
            assert testinfo_page.get_log_text() == random_log_text, "Поле логов имеет некорректное значение"

        with allure.step("Open Img attachment file"):
            testinfo_page.right_click_img_attach()
            ContextMenuUtils.click_in_context_menu()
            assert testinfo_page.is_page_displayed(), "Страница созданного теста не открыта"
            BrowserUtils.get_switch_to_last_tab()
            assert testinfo_page.img_form.is_page_displayed(), "Форма с изображением не открыта"

        with allure.step("Comparison images"):
            file_name_comparison = TestManager().get_test_data().file_name_comparison
            BrowserUtils.get_page_screenshot_in_file(file_name_comparison)
            assert ImageUtils.get_image_comparison_by_hash(TestManager().get_test_data().size,
                                                           TestManager().get_test_data().max_val,
                                                           TestManager().get_test_data().bit_range,
                                                           img_file_name, file_name_comparison), "Скриншот не соотвествует отправленному"
