import allure
import requests
from homework22.test_api_qwertyqa.endpoints.endpoint import Endpoint


class GetPost(Endpoint):
    @allure.step("Get a post")
    def get_in_post(self, post_id):
        self.response = requests.get(f"{self.url}/{post_id}",
                                     headers=self.headers)
        self.json = self.response.json()
        return self.response

    @allure.step("Check that id is correct")
    def check_body_id(self, post_id):
        assert self.json["id"] == post_id, "ID is incorrect"
