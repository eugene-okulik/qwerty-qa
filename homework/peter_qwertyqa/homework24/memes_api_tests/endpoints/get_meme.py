import allure
import requests

from homework24.memes_api_tests.endpoints.endpoint import Endpoint


class GetMeme(Endpoint):
    @allure.step("Get all memes")
    def get_all_meme(self):
        self.response = requests.get(f"{self.url}/meme", headers=self.headers)
        if self.response.status_code == 200:
            self.json = self.response.json()

        return self.response

    @allure.step("Get meme by id")
    def get_meme_by_id(self, meme_id):
        self.response = requests.get(f"{self.url}/meme/{meme_id}", headers=self.headers)

        if self.response.status_code == 200:
            self.json = self.response.json()

        return self.response

    @allure.step("Check that id is correct")
    def check_body_id(self, id_meme):
        assert self.json["id"] == id_meme, "ID is incorrect"

    @allure.step("Check that response is a list")
    def check_body_is_list(self):
        assert isinstance(self.json["data"], list), "Response data is not a list"

    @allure.step("Check that response is a dict")
    def check_body_in_dict(self):
        assert isinstance(self.json, dict)

    @allure.step("Check that status code is correct")
    def check_status_code(self):
        assert self.response.status_code == 200
