import allure


class Endpoint:
    url = "http://objapi.course.qa-practice.com/object"
    response = None
    json = None
    headers = {"Content-type": "application/json"}

    @allure.step("Check that body name")
    def check_body_name(self, body):
        assert self.json["name"] == body["name"]

    @allure.step("Check that Status code is incorrect")
    def check_status_code(self):
        assert self.response.status_code == 200
