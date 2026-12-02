import allure

from scooter_api import get_orders


@allure.feature("Заказы")
@allure.story("Список заказов")
class TestOrderList:
    @allure.title("Запрос списка заказов возвращает 200 и массив orders")
    def test_get_orders_returns_list(self):
        response = get_orders({"limit": 1, "page": 0})

        assert response.status_code == 200
        orders = response.json()["orders"]
        assert isinstance(orders, list)
        for order in orders:
            assert isinstance(order, dict)
