import base64


class FileUtils:
    @staticmethod
    def base_64_encode(file_name):
        with open(file_name, "rb") as file:
            encoded_string = base64.b64encode(file.read())
        return encoded_string.decode('ascii')
