def test_get_all_memes(get_meme):
    get_meme.get_all_meme()
    get_meme.check_status_code()
    get_meme.check_body_is_list()


def test_get_meme(
    get_meme,
    new_meme,
):
    get_meme.get_meme_by_id(new_meme)
    get_meme.check_body_id(new_meme)
    get_meme.check_status_code()
    get_meme.check_body_in_dict()


def test_get_meme_not_found(get_meme):
    get_meme.get_meme_by_id(999999999)
    get_meme.check_status_code_not_found()


def test_get_all_memes_without_token(get_meme_without_token):
    get_meme_without_token.get_all_meme()
    get_meme_without_token.check_status_code_unauthorized()


def test_get_meme_by_id_without_token(get_meme_without_token, new_meme):
    get_meme_without_token.get_meme_by_id(new_meme)
    get_meme_without_token.check_status_code_unauthorized()
