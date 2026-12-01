import allure
import pytest

from scooter_api import cleanup_order, create_order


@allure.feature("Заказы")
@allure.story("Создание заказа")
class TestOrderCreation:
    @allure.title("Создание заказа ({param_id}) возвращает 201 и track")
    @pytest.mark.parametrize(
        "colors",
        [
            pytest.param(["BLACK"], id="BLACK"),
            pytest.param(["GREY"], id="GREY"),
            pytest.param(["BLACK", "GREY"], id="BLACK и GREY"),
            pytest.param(None, id="без цвета"),
        ],
    )
    def test_create_order_returns_track(self, order_payload, colors):
        if colors is not None:
            order_payload["color"] = colors

        status_code = None
        track = None
        try:
            response = create_order(order_payload)
            status_code = response.status_code

            assert status_code == 201
            track = response.json()["track"]
            assert type(track) is int and track > 0
        finally:
            cleanup_order(order_payload, status_code, track)
