from uuid import uuid4

import allure
import pytest

from data import DUPLICATE_LOGIN_MESSAGE, MISSING_FIELDS_MESSAGE
from helpers import courier_payload


@allure.feature("Курьеры")
@allure.story("Создание курьера")
class TestCourierCreation:
    @allure.title("Создание курьера возвращает 201 и ok=true")
    def test_create_courier_with_valid_data(self, create_courier):
        response = create_courier(courier_payload())

        assert response.status_code == 201
        body = response.json()
        assert body == {"ok": True}
        assert body["ok"] is True

    @allure.title("Повтор регистрации с теми же данными возвращает 409")
    def test_create_identical_courier_returns_conflict(self, create_courier):
        data = courier_payload()
        first_response = create_courier(data)
        assert first_response.status_code == 201

        response = create_courier(data)

        assert response.status_code == 409
        assert response.json()["message"] == DUPLICATE_LOGIN_MESSAGE

    @allure.title("Регистрация с занятым логином и другими данными возвращает 409")
    def test_create_courier_with_existing_login_returns_conflict(self, create_courier):
        original = courier_payload()
        data = {
            "login": original["login"],
            "password": uuid4().hex,
            "firstName": "Другой",
        }
        first_response = create_courier(original)
        assert first_response.status_code == 201
        assert first_response.json()["ok"] is True

        response = create_courier(data)

        assert response.status_code == 409
        assert response.json()["message"] == DUPLICATE_LOGIN_MESSAGE

    @allure.title("Регистрация без поля {missing_field} возвращает 400")
    @pytest.mark.parametrize("missing_field", ["login", "password", "firstName"])
    def test_create_courier_without_required_field_returns_bad_request(
        self, create_courier, missing_field
    ):
        data = courier_payload()
        del data[missing_field]

        response = create_courier(data)

        assert response.status_code == 400
        assert response.json()["message"] == MISSING_FIELDS_MESSAGE
