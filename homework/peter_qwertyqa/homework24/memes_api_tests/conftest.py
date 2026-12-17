import json
from pathlib import Path

import pytest
from homework24.memes_api_tests.data import meme_body
from homework24.memes_api_tests.endpoints.authorize import Authorize
from homework24.memes_api_tests.endpoints.create_meme import CreateMeme
from homework24.memes_api_tests.endpoints.delete_meme import DeleteMeme
from homework24.memes_api_tests.endpoints.get_meme import GetMeme
from homework24.memes_api_tests.endpoints.update_meme import UpdateMeme


@pytest.fixture(scope="session")
def token():
    authorize = Authorize()
    token_file = Path(__file__).parent / "token.json"
    token = None

    if token_file.exists():
        token = json.loads(token_file.read_text())

    if token:
        authorize.check_token(token)

    if not token or authorize.response.status_code != 200:
        response = authorize.create_token("Ivan")
        assert response.status_code == 200

        token = response.json()["token"]
        token_file.write_text(json.dumps(token))

        authorize.check_token(token)
        assert authorize.response.status_code == 200

    return token


@pytest.fixture()
def create_meme(token):
    return CreateMeme(token)


@pytest.fixture()
def get_meme(token):
    return GetMeme(token)


@pytest.fixture()
def delete_meme(token):
    return DeleteMeme(token)


@pytest.fixture()
def update_meme(token):
    return UpdateMeme(token)


@pytest.fixture()
def new_meme(create_meme, delete_meme, get_meme):

    response = create_meme.create_meme(meme_body)
    create_meme.check_status_code()

    id_meme = response.json()["id"]

    yield id_meme

    response = get_meme.get_meme_by_id(id_meme)
    if response.status_code == 200:
        delete_meme.delete_meme(id_meme)


@pytest.fixture()
def get_meme_without_token():
    return GetMeme()


@pytest.fixture()
def create_meme_without_token():
    return CreateMeme()


@pytest.fixture()
def delete_meme_without_token():
    return DeleteMeme()
