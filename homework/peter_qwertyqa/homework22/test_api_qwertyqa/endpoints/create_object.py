import allure
import requests

from homework22.test_api_qwertyqa.endpoints.endpoint import Endpoint


class CreateObject(Endpoint):
    @allure.step("Create new object")
    def create_new_object(self, body, headers=None):
        headers = headers if headers else self.headers
        self.response = requests.post(self.url, json=body, headers=headers)

        self.json = None

        if (self.response.headers.get("Content-Type", "")
                .startswith("application/json")):
            self.json = self.response.json()

        return self.response

    @allure.step("Check negative status code")
    def check_status_code_neg(self):
        assert self.response.status_code == 400
