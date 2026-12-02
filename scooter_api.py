import json

import allure
import requests

from config import BASE_URL, READ_TIMEOUT


def create_courier(data):
    with allure.step("Создать курьера"):
        return requests.post(f"{BASE_URL}/courier", json=data, timeout=READ_TIMEOUT)


def login_courier(data):
    with allure.step("Авторизоваться как курьер"):
        return requests.post(f"{BASE_URL}/courier/login", json=data, timeout=READ_TIMEOUT)


@allure.step("Удалить курьера с id={courier_id}")
def delete_courier(courier_id):
    return requests.delete(f"{BASE_URL}/courier/{courier_id}", timeout=READ_TIMEOUT)


def cleanup_courier(data, creation_response):
    login = data.get("login")
    password = data.get("password")
    if not login or not password:
        return

    created = creation_response is not None and creation_response.status_code == 201
    if creation_response is not None and not created and creation_response.status_code < 500:
        return

    credentials = {"login": login, "password": password}
    response = login_courier(credentials)
    if response.status_code in (502, 503, 504):
        response = login_courier(credentials)
    if response.status_code == 404 and not created:
        return

    assert response.status_code == 200, f"Поиск курьера для удаления вернул {response.status_code}"
    courier_id = response.json()["id"]
    assert type(courier_id) is int and courier_id > 0
    response = delete_courier(courier_id)
    assert response.status_code == 200, f"Удаление курьера вернуло {response.status_code}"
    assert response.json()["ok"] is True


def create_order(data):
    with allure.step("Создать заказ"):
        return requests.post(f"{BASE_URL}/orders", json=data, timeout=READ_TIMEOUT)


@allure.step("Получить список заказов")
def get_orders(params):
    return requests.get(f"{BASE_URL}/orders", params=params, timeout=READ_TIMEOUT)


@allure.step("Отменить заказ с track={track}")
def cancel_order(track):
    return requests.put(
        f"{BASE_URL}/orders/cancel", params={"track": track}, timeout=READ_TIMEOUT
    )


def cleanup_order(data, creation_response):
    track = None
    if creation_response is not None:
        status_code = creation_response.status_code
        if status_code == 201:
            body = creation_response.json()
            track = body.get("track")
        elif status_code < 500:
            return

    if type(track) is not int or track <= 0:
        track = find_order_track(data)
    assert type(track) is int and track > 0, (
        f"Не удалось найти заказ для отмены: {data['comment']}"
    )

    response = cancel_order(track)
    assert response.status_code == 200, f"Отмена заказа вернула {response.status_code}"
    assert response.json()["ok"] is True


def find_order_track(data):
    stations = json.dumps([data["metroStation"]])
    for page in range(3):
        response = get_orders({
            "limit": 30,
            "page": page,
            "nearestStation": stations,
        })
        assert response.status_code == 200, f"Поиск заказа вернул {response.status_code}"
        orders = response.json()["orders"]
        for order in orders:
            if order.get("comment") == data["comment"]:
                return order.get("track")
        if len(orders) < 30:
            break
    return None
