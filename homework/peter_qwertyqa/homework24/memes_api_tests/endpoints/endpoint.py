import allure


class Endpoint:
    url = "http://memesapi.course.qa-practice.com"
    response = None
    json = None

    def __init__(self, token=None):
        self.token = token
        self.headers = {}
        if token:
            self.headers["Authorization"] = token

    # Status code checks

    @allure.step("Check that status code is 200")
    def check_status_code(self):
        assert self.response.status_code == 200

    @allure.step("Check that status code is 401")
    def check_status_code_unauthorized(self):
        assert self.response.status_code == 401

    @allure.step("Check that status code is 404")
    def check_status_code_not_found(self):
        assert self.response.status_code == 404

    @allure.step("Check that status code is 405")
    def check_status_code_not_allowed(self):
        assert self.response.status_code == 405

    # Response body checks

    @allure.step("Check that text is correct")
    def check_body_text(self, body):
        assert self.json["text"] == body["text"]

    @allure.step("Check that URL is correct")
    def check_body_url(self, body):
        assert self.json["url"] == body["url"]

    @allure.step("Check that tags are correct")
    def check_body_tags(self, body):
        assert self.json["tags"] == body["tags"]

    @allure.step("Check that info is correct")
    def check_body_info(self, body):
        assert self.json["info"] == body["info"]

    @allure.step("Check that id is correct")
    def check_body_id(self, meme_id):
        assert int(self.json["id"]) == meme_id, "ID is incorrect"
