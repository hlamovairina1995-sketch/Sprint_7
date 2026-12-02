import pytest

import scooter_api


@pytest.fixture
def create_courier(request):
    registered_couriers = set()

    def create(data):
        login = data.get("login")
        password = data.get("password")
        if not login or not password:
            return scooter_api.create_courier(data)

        credentials = {"login": login, "password": password}
        key = (login, password)
        response = None

        def remove_courier():
            scooter_api.cleanup_courier(credentials, response)

        has_cleanup = key in registered_couriers
        if not has_cleanup:
            request.addfinalizer(remove_courier)

        response = scooter_api.create_courier(data)
        if response.status_code == 201:
            if has_cleanup:
                request.addfinalizer(remove_courier)
            registered_couriers.add(key)
        return response

    return create


@pytest.fixture
def create_order(request):
    def create(data):
        order_data = data.copy()
        response = None

        def remove_order():
            scooter_api.cleanup_order(order_data, response)

        request.addfinalizer(remove_order)
        response = scooter_api.create_order(order_data)
        return response

    return create
