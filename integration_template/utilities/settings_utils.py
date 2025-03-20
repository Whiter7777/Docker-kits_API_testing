import configparser
from py_selenium_auto_core.utilities.root_path_helper import RootPathHelper
import os
from pathlib import Path


class SettingsUtils:
    _config = configparser.ConfigParser()
    _base_dir = RootPathHelper.current_root_path(__file__)
    _config_file_path = Path(
        os.path.join(_base_dir, "utilities/config.ini")
    ).resolve()

    @classmethod
    def get_login(cls):
        cls._config.read(cls._config_file_path)
        login = cls._config.get("Settings", "login")
        return login

    @classmethod
    def get_password(cls):
        cls._config.read(cls._config_file_path)
        password = cls._config.get("Settings", "password")
        return password
