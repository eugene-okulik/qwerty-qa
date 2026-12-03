import allure
import requests

from homework24.memes_api_tests.endpoints.endpoint import Endpoint


class DeleteMeme(Endpoint):
    @allure.step("Delete Meme")
    def delete_meme(self, id_meme):
        self.response = requests.delete(
            f"{self.url}/meme/{id_meme}", headers=self.headers
        )

        return self.response
