def test_delete_meme(new_meme, delete_meme, get_meme):
    delete_meme.delete_meme(new_meme)
    delete_meme.check_status_code()
    get_meme.get_meme_by_id(new_meme)
    get_meme.check_status_code_not_found()


def test_delete_meme_without_token(delete_meme_without_token, new_meme):
    delete_meme_without_token.delete_meme(new_meme)
    delete_meme_without_token.check_status_code_unauthorized()


def test_delete_meme_not_found(delete_meme):
    delete_meme.delete_meme(999999)
    delete_meme.check_status_code_not_found()
