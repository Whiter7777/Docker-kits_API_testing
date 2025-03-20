from pydantic import BaseModel


class ParamsModel(BaseModel):
    variant: str
    project_id: str
    sid: str
    project_name: str
    test_name:str
    method_name: str
    env: str
    test_id: str