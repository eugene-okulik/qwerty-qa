meme_body = {
    "text": "Test meme",
    "url": "https://i.pinimg.com/736x/ed/55/0e/ed550e67d93755d22bca9cae2f202113.jpg",
    "tags": ["meme", "test"],
    "info": {"description": "Test meme description"},
}

updated_meme_body = {
    "text": "Updated test meme",
    "url": "https://i.pinimg.com/736x/ed/55/0e/ed550e67d93755d22bca9cae2f202113.jpg",
    "tags": ["updated", "test"],
    "info": {"description": "Updated test description"},
}

negative_meme_body = {
    "text": "Test meme",
    "url": "https://i.pinimg.com/736x/ed/55/0e/ed550e67d93755d22bca9cae2f202113.jpg",
    "tags": ["meme", "test"],
}


meme_body_without_text = {
    "url": meme_body["url"],
    "tags": meme_body["tags"],
    "info": meme_body["info"],
}

meme_body_without_url = {
    "text": meme_body["text"],
    "tags": meme_body["tags"],
    "info": meme_body["info"],
}

meme_body_without_tags = {
    "text": meme_body["text"],
    "url": meme_body["url"],
    "info": meme_body["info"],
}

meme_body_without_info = {
    "text": meme_body["text"],
    "url": meme_body["url"],
    "tags": meme_body["tags"],
}

user_name = "Ivan"
