import allure
import requests

from homework24.memes_api_tests.endpoints.endpoint import Endpoint


class UpdateMeme(Endpoint):
    @allure.step("Update  Meme")
    def put_meme(self, body, id_meme):
        body = body.copy()
        body["id"] = id_meme

        self.response = requests.put(
            f"{self.url}/meme/{id_meme}", json=body, headers=self.headers
        )

        if self.response.status_code == 200:
            self.json = self.response.json()

        return self.response

    def patch_meme(self, body, id_meme):
        self.response = requests.patch(
            f"{self.url}/meme/{id_meme}", json=body, headers=self.headers
        )

        if self.response.status_code == 200:
            self.json = self.response.json()
        return self.response
