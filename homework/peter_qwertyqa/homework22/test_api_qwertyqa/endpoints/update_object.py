import allure
import requests

from homework22.test_api_qwertyqa.endpoints.endpoint import Endpoint


class UpdateObject(Endpoint):
    @allure.step("Update a object")
    def make_changes_in_object(self, object_id, body, headers=None):
        headers = headers if headers else self.headers
        self.response = requests.put(
            f"{self.url}/{object_id}", json=body, headers=headers
        )
        self.json = self.response.json()
        return self.response

    def make_changes_in_object_patch(self, object_id, body, headers=None):
        headers = headers if headers else self.headers
        self.response = requests.patch(
            f"{self.url}/{object_id}", json=body, headers=headers
        )
        self.json = self.response.json()
        return self.response

    @allure.step("Check that color and size are correct")
    def check_body_data(self, body):
        assert self.json["data"]["color"] == body["data"]["color"]
        assert self.json["data"]["size"] == body["data"]["size"]
