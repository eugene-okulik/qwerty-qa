import pytest

from homework22.test_api_qwertyqa.data import negative_data, object_data


@pytest.mark.parametrize("name, color, size", object_data)
def test_post_object_test(create_object, name, color, size):
    body = {"name": name, "data": {"color": color, "size": size}}

    create_object.create_new_object(body)
    create_object.check_status_code()
    create_object.check_body_name(body)


@pytest.mark.parametrize("body", negative_data)
def test_post_object_negative(create_object, body):
    create_object.create_new_object(body)
    create_object.check_status_code_neg()


def test_get_object(get_object, new_object):
    get_object.get_in_object(new_object)
    get_object.check_status_code()
    get_object.check_body_id(new_object)


def test_put_object_test(update_object, new_object):
    body = {"name": "Test Object 2",
            "data": {"color": "grey", "size": "small"}}

    update_object.make_changes_in_object(new_object, body)
    update_object.check_status_code()
    update_object.check_body_name(body)
    update_object.check_body_data(body)


def test_patch_object_test(update_object, new_object):
    body = {"name": "Test Object 335"}

    update_object.make_changes_in_object_patch(new_object, body)
    update_object.check_status_code()
    update_object.check_body_name(body)


def test_delete_object_test(delete_object, new_object):
    delete_object.delete_object(new_object)
    delete_object.check_status_code()
