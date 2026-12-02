import allure
import pytest

from helpers import order_payload


@allure.feature("Заказы")
@allure.story("Создание заказа")
class TestOrderCreation:
    @allure.title("Создание заказа ({param_id}) возвращает 201 и track")
    @pytest.mark.parametrize(
        "color_data",
        [
            pytest.param({"color": ["BLACK"]}, id="BLACK"),
            pytest.param({"color": ["GREY"]}, id="GREY"),
            pytest.param({"color": ["BLACK", "GREY"]}, id="BLACK и GREY"),
            pytest.param({}, id="без цвета"),
        ],
    )
    def test_create_order_returns_track(self, create_order, color_data):
        data = order_payload()
        data.update(color_data)

        response = create_order(data)

        assert response.status_code == 201
        track = response.json()["track"]
        assert type(track) is int
        assert track > 0
