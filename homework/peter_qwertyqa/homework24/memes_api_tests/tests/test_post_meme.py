from homework24.memes_api_tests.data import (
    meme_body,
    meme_body_without_info,
    meme_body_without_tags,
    meme_body_without_text,
    meme_body_without_url,
)


def test_create_meme(create_meme):
    create_meme.create_meme(meme_body)

    create_meme.check_status_code()
    create_meme.check_body_id()
    create_meme.check_body_info(meme_body)
    create_meme.check_body_tags(meme_body)
    create_meme.check_body_text(meme_body)
    create_meme.check_body_url(meme_body)


def test_create_meme_without_token(create_meme_without_token):
    create_meme_without_token.create_meme(meme_body)
    create_meme_without_token.check_status_code_unauthorized()


def test_create_meme_without_text(create_meme):
    create_meme.create_meme(meme_body_without_text)


def test_create_meme_without_url(create_meme):
    create_meme.create_meme(meme_body_without_url)


def test_create_meme_without_tags(create_meme):
    create_meme.create_meme(meme_body_without_tags)


def test_create_meme_without_info(create_meme):
    create_meme.create_meme(meme_body_without_info)
