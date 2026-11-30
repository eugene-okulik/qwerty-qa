from homework22.test_api_qwertyqa.endpoints.endpoint import Endpoint
import requests
import allure

class DeletePost(Endpoint):
    @allure.step('Delete a post')
    def delete_post(self, post_id):
        self.response = requests.delete(
            f'{self.url}/{post_id}'
        )
        return self.response

