import configparser
from py_selenium_auto_core.utilities.root_path_helper import RootPathHelper
import os
from pathlib import Path


class LoginPasswordUtils:
    @staticmethod
    def get_login_and_password():
        config = configparser.ConfigParser()
        base_dir = RootPathHelper.current_root_path(__file__)
        config_file_path = Path(
            os.path.join(base_dir, "utilities/config.ini")
        ).resolve()

        config.read(config_file_path)
        login = config.get("Settings", "login")
        password = config.get("Settings", "password")
        return {"login": login, "password": password}
