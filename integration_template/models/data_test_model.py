from pydantic import BaseModel
from integration_template.models.model_test import ModelTest


class DataTestModel(BaseModel):
    variant: int
    cookie_name: str
    footer: str
    project_id: int
    project_name: str
    alert_message: str
    SID: str
    env: str
    test: ModelTest
    img_file_name: str
    data_name: str
    content_type_name: str
    content_type_img: str
    file_name_comparison: str
    size: tuple
    max_val: int
    bit_range: int
    letters_quant_in_range: tuple
    words_num: int
