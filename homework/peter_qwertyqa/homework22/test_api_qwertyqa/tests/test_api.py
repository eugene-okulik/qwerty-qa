import allure

def test_get_object(get_post_end, new_object):
    get_post_end.get_in_post(new_object)
    get_post_end.check_status_code()


def test_post_object_test(create_post_end,object_data):
    name, color, size = object_data
    with allure.step('Prepare test data'):
        body = {
        "name": name,
        "data": {
            "color": color,
            "size": size
            }
        }


    create_post_end.new_post(body)
    create_post_end.check_status_code()
    create_post_end.check_body_name(body)


def test_post_object_negative(create_post_end, negative_data):

    with allure.step('Prepare negative test data'):
        body = negative_data

    create_post_end.new_post(body)
    create_post_end.check_status_code_neg()



def test_put_object_test(update_post_end,new_object):
    body = {
        "name": "Test Object 2",
        "data": {
            "color": "grey",
            "size": "small"
        }
    }

    update_post_end.make_changes_in_post(new_object, body)
    update_post_end.check_body_name(body)
    update_post_end.check_status_code()


def test_patch_object_test(update_post_end,new_object):
    body = {
        "name": "Test Object 335"
    }
    update_post_end.make_changes_in_post_patch(new_object, body)
    update_post_end.check_body_name(body)
    update_post_end.check_status_code()


def test_delete_object_test(delete_post_end, new_object):
    delete_post_end.delete_post(new_object)
    delete_post_end.check_status_code()



