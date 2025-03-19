from py_selenium_auto_core.utilities.root_path_helper import RootPathHelper
import os
from pathlib import Path
from integration_template.utilities.json_utils import JsonUtils
from integration_template.models.config_model import ConfigModel


class Configuration:
    BASE_DIR = RootPathHelper.current_root_path(__file__)
    config_file_path = Path(os.path.join(BASE_DIR, "resources", "config.json")).resolve()

    @classmethod
    def get_config_data(cls):
        return ConfigModel.model_validate_json(JsonUtils().deserialize_json(cls.config_file_path))
