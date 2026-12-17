import requests

from homework24.memes_api_tests.endpoints.endpoint import Endpoint


class Authorize(Endpoint):
    def create_token(self, name):
        self.response = requests.post(self.url + "/authorize", json={"name": name})
        self.json = self.response.json()
        return self.response

    def check_token(self, token):
        self.response = requests.get(self.url + f"/authorize/{token}")

        return self.response

    def get_token(self):
        return self.json["token"]
