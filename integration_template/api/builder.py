class Builder:

    @staticmethod
    def get_start_url(start_url, login, password):
        return start_url.format(login, password)

    @staticmethod
    def get_token(client, get_token_route, variant):
        return client.post(get_token_route.format(variant))

    @staticmethod
    def get_list_of_tests_json(client, get_list_of_tests, project_id):
        return client.post(get_list_of_tests.format(project_id))

    @staticmethod
    def create_new_test(client, new_test_route, sid, project_name, test_name, method_name, env):
        return client.post(new_test_route.format(sid, project_name, test_name, method_name, env))

    @staticmethod
    def add_logs(client, logs_route, test_id, data):
        return client.post(logs_route.format(test_id), data=data)

    @staticmethod
    def add_attachment(client, attach_route, test_id, data):
        return client.post(attach_route.format(test_id), json=data)
