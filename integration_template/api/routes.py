from enum import Enum


class Routes(str, Enum):
    TOKEN = "/token/get/?variant={}"
    JSON_LIST = "/test/get/json?projectId={}"
    NEW_TEST = "test/put?SID={}&projectName={}&testName={}&methodName={}&env={}"
    ADD_LOGS = "/test/put/log?testId={}"
    ADD_ATTACH = "/test/put/attachment?testId={}"

    def __str__(self):
        return self.value
