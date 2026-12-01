from uuid import uuid4

import allure
import pytest

from scooter_api import cleanup_courier, create_courier, login_courier


MISSING_FIELDS_MESSAGE = "Недостаточно данных для входа"
COURIER_NOT_FOUND_MESSAGE = "Учетная запись не найдена"


@allure.feature("Курьеры")
@allure.story("Авторизация курьера")
class TestCourierLogin:
    @allure.title("Авторизация зарегистрированного курьера возвращает 200 и id")
    def test_login_registered_courier_returns_id(self, courier_payload, courier_credentials):
        creation_response = None
        try:
            creation_response = create_courier(courier_payload)
            assert creation_response.status_code == 201
            assert creation_response.json()["ok"] is True

            response = login_courier(courier_credentials)

            assert response.status_code == 200
            courier_id = response.json()["id"]
            assert type(courier_id) is int and courier_id > 0
        finally:
            cleanup_courier(courier_payload, creation_response)

    @allure.title("Авторизация без поля {missing_field} возвращает 400")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_login_without_required_field_returns_bad_request(self, courier_credentials, missing_field):
        del courier_credentials[missing_field]

        response = login_courier(courier_credentials)

        assert response.status_code == 400
        assert response.json()["message"] == MISSING_FIELDS_MESSAGE

    @allure.title("Авторизация с неверным полем {invalid_field} возвращает 404")
    @pytest.mark.parametrize("invalid_field", ["login", "password"])
    def test_login_with_wrong_credentials_returns_not_found(
        self, courier_payload, courier_credentials, invalid_field
    ):
        courier_credentials[invalid_field] = uuid4().hex
        creation_response = None
        try:
            creation_response = create_courier(courier_payload)
            assert creation_response.status_code == 201
            assert creation_response.json()["ok"] is True

            response = login_courier(courier_credentials)

            assert response.status_code == 404
            assert response.json()["message"] == COURIER_NOT_FOUND_MESSAGE
        finally:
            cleanup_courier(courier_payload, creation_response)

    @allure.title("Авторизация незарегистрированного курьера возвращает 404")
    def test_login_unregistered_courier_returns_not_found(self, courier_credentials):
        response = login_courier(courier_credentials)

        assert response.status_code == 404
        assert response.json()["message"] == COURIER_NOT_FOUND_MESSAGE
