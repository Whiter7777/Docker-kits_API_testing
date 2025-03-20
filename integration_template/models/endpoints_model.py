from pydantic import BaseModel


class EndpointsModel(BaseModel):
    token: str
    json_list: str
    new_test: str
    add_logs: str
    add_attach: str
