import pytest


@pytest.fixture(
    params=[
        ("Test Object", "black", "big"),
        ("Phone", "white", "small"),
        ("Book", "blue", "medium"),
    ]
)
def object_data(request):
    return request.param


@pytest.fixture(
    params=[
        {"data": {"color": "black", "size": "big"}},
        {"name": "Phone", "data": "wrong_data"},
    ]
)
def negative_data(request):
    return request.param
