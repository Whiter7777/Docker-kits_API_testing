from pydantic import BaseModel


class ModelTest(BaseModel):
    testName: str
    methodName: str
