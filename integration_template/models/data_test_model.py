from pydantic import BaseModel
from integration_template.models.endpoints_model import EndpointsModel
from integration_template.models.params_model import ParamsModel


class DataTestModel(BaseModel):
    endpoints: EndpointsModel
    params: ParamsModel
    variant: int
    cookie_name: str
    footer: str
    testing_project: str
    project_id: int
    project_name: str
    alert_message: str
    SID: str
    env: str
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
