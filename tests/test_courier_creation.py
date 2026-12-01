from uuid import uuid4

import allure
import pytest

from scooter_api import cleanup_courier, create_courier


MISSING_FIELDS_MESSAGE = "Недостаточно данных для создания учетной записи"
DUPLICATE_LOGIN_MESSAGE = "Этот логин уже используется. Попробуйте другой."


@allure.feature("Курьеры")
@allure.story("Создание курьера")
class TestCourierCreation:
    @allure.title("Создание курьера возвращает 201 и ok=true")
    def test_create_courier_with_valid_data(self, courier_payload):
        response = None
        try:
            response = create_courier(courier_payload)

            assert response.status_code == 201
            body = response.json()
            assert body == {"ok": True}
            assert body["ok"] is True
        finally:
            cleanup_courier(courier_payload, response)

    @allure.title("Повтор регистрации с теми же данными возвращает 409")
    def test_create_identical_courier_returns_conflict(self, courier_payload):
        first_response = None
        try:
            first_response = create_courier(courier_payload)
            assert first_response.status_code == 201

            response = create_courier(courier_payload)

            assert response.status_code == 409
            assert response.json()["message"] == DUPLICATE_LOGIN_MESSAGE
        finally:
            cleanup_courier(courier_payload, first_response)

    @allure.title("Регистрация с занятым логином и другими данными возвращает 409")
    def test_create_courier_with_existing_login_returns_conflict(self, courier_payload):
        data = {
            "login": courier_payload["login"],
            "password": uuid4().hex,
            "firstName": "Другой",
        }
        first_response = None
        try:
            first_response = create_courier(courier_payload)
            assert first_response.status_code == 201
            assert first_response.json()["ok"] is True

            response = None
            try:
                response = create_courier(data)

                assert response.status_code == 409
                assert response.json()["message"] == DUPLICATE_LOGIN_MESSAGE
            finally:
                cleanup_courier(data, response)
        finally:
            cleanup_courier(courier_payload, first_response)

    @allure.title("Регистрация без поля {missing_field} возвращает 400")
    @pytest.mark.parametrize("missing_field", ["login", "password", "firstName"])
    def test_create_courier_without_required_field_returns_bad_request(self, courier_payload, missing_field):
        del courier_payload[missing_field]
        response = None
        try:
            response = create_courier(courier_payload)

            assert response.status_code == 400
            assert response.json()["message"] == MISSING_FIELDS_MESSAGE
        finally:
            cleanup_courier(courier_payload, response)
