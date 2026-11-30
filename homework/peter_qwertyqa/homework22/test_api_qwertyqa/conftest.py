import pytest
from homework22.test_api_qwertyqa.endpoints.create_post import CreatePost
from homework22.test_api_qwertyqa.endpoints.delete_post import DeletePost
from homework22.test_api_qwertyqa.endpoints.get_post import GetPost
from homework22.test_api_qwertyqa.endpoints.update_post import UpdatePost


@pytest.fixture()
def create_post_end():
    return CreatePost()

@pytest.fixture()
def update_post_end():
    return UpdatePost()

@pytest.fixture()
def delete_post_end():
    return DeletePost()

@pytest.fixture()
def get_post_end():
    return GetPost()

@pytest.fixture()
def new_object(create_post_end):
    body = {
        "name": "Test Object",
        "data": {
            "color": "black",
            "size": "big"
        }
    }

    response = create_post_end.new_post(body)
    return response.json()['id']

@pytest.fixture(autouse=True)
def all_start():
    print("before test")
    yield
    print("after test")


@pytest.fixture(scope='session', autouse=True)
def start():
    print("Start testing")
    yield
    print("Testing completed")