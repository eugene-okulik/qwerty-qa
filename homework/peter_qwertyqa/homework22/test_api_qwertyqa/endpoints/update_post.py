from homework22.test_api_qwertyqa.endpoints.endpoint import Endpoint
import requests
import allure


class UpdatePost(Endpoint):
    @allure.step('Update a post')
    def make_changes_in_post(self,post_id,body,headers = None):
        headers = headers if headers else self.headers
        self.response = requests.put(
            f'{self.url}/{post_id}',
            json=body,
            headers=headers
        )
        self.json = self.response.json()
        return self.response

    def make_changes_in_post_patch(self,post_id,body,headers = None):
        headers = headers if headers else self.headers
        self.response = requests.patch(
            f'{self.url}/{post_id}',
            json=body,
            headers=headers
        )
        self.json = self.response.json()
        return self.response