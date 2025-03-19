from pydantic import BaseModel


class ConfigModel(BaseModel):
    startUrl: str
    apiUrl: str
