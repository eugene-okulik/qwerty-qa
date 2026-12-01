import allure
import requests

from homework22.test_api_qwertyqa.endpoints.endpoint import Endpoint


class GetObject(Endpoint):
    @allure.step("Get a object")
    def get_in_object(self, object_id):
        self.response = requests.get(f"{self.url}/{object_id}",
                                     headers=self.headers)
        self.json = self.response.json()
        return self.response

    @allure.step("Check that id is correct")
    def check_body_id(self, object_id):
        assert self.json["id"] == object_id, "ID is incorrect"
