import base64


class FileUtils:
    @staticmethod
    def encode_in_base_64(file_name):
        with open(file_name, "rb") as file:
            encoded_string = base64.b64encode(file.read())
        return encoded_string.decode('ascii')
