from homework24.memes_api_tests.data import updated_meme_body


def test_patch_meme(new_meme, update_meme):
    update_meme.patch_meme(updated_meme_body, new_meme)
    update_meme.check_status_code_not_allowed()
