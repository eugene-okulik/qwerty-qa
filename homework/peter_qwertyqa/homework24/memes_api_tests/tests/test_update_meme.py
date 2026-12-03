from homework24.memes_api_tests.data import updated_meme_body


def test_update_meme(new_meme, update_meme):
    update_meme.put_meme(updated_meme_body, new_meme)

    update_meme.check_status_code()
    update_meme.check_body_id(new_meme)
    update_meme.check_body_text(updated_meme_body)
    update_meme.check_body_url(updated_meme_body)
    update_meme.check_body_tags(updated_meme_body)
    update_meme.check_body_info(updated_meme_body)
