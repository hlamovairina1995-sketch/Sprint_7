from uuid import uuid4

import allure
import pytest

from data import COURIER_NOT_FOUND_MESSAGE, MISSING_LOIGIN_FIELDS_MESSAGE
from helpers import courier_credentials, courier_payload
from scooter_api import login_courier


@allure.feature("Курьеры")
@allure.story("Авторизация курьера")
class TestCourierLogin:
    @allure.title("Авторизация зарегистрированного курьера возвращает 200 и id")
    def test_login_registered_courier_returns_id(self, create_courier):
        data = courier_payload()
        creation_response = create_courier(data)
        assert creation_response.status_code == 201
        assert creation_response.json()["ok"] is True

        courier = {"login": data["login"], "password": data["password"]}
        response = login_courier(courier)

        assert response.status_code == 200
        courier_id = response.json()["id"]
        assert type(courier_id) is int
        assert courier_id > 0

    @allure.title("Авторизация без поля {missing_field} возвращает 400")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_login_without_required_field_returns_bad_request(self, missing_field):
        courier = courier_credentials()
        del courier[missing_field]

        response = login_courier(courier)

        assert response.status_code == 400
        assert response.json()["message"] == MISSING_LOIGIN_FIELDS_MESSAGE

    @allure.title("Авторизация с неверным полем {invalid_field} возвращает 404")
    @pytest.mark.parametrize("invalid_field", ["login", "password"])
    def test_login_with_wrong_credentials_returns_not_found(
        self, create_courier, invalid_field
    ):
        data = courier_payload()
        creation_response = create_courier(data)
        assert creation_response.status_code == 201
        assert creation_response.json()["ok"] is True

        courier = {"login": data["login"], "password": data["password"]}
        courier[invalid_field] = uuid4().hex
        response = login_courier(courier)

        assert response.status_code == 404
        assert response.json()["message"] == COURIER_NOT_FOUND_MESSAGE

    @allure.title("Авторизация незарегистрированного курьера возвращает 404")
    def test_login_unregistered_courier_returns_not_found(self):
        response = login_courier(courier_credentials())

        assert response.status_code == 404
        assert response.json()["message"] == COURIER_NOT_FOUND_MESSAGE
