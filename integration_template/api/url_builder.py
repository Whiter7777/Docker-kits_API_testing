class UrlBuilder:

    @staticmethod
    def get_api_url(client, endpoint, **kwargs):
        return client.post(endpoint, **kwargs)

    @staticmethod
    def get_start_url(start_url, login, password):
        return start_url.format(login, password)
