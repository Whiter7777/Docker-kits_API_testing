class AssertionBase:

    @staticmethod
    def assert_status_code(response, expected_code):
        assert expected_code == response.status_code, "Полученный код ответа не соответствует ожидаемому"
