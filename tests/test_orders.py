import requests
import pytest
import allure

from generators import OrderData
from order_methods import OrderMethods
from data import Url


class TestOrders:

    @allure.title("Создание заказа с цветами: {color}")
    @pytest.mark.parametrize('color', [[], ["BLACK"], ["GREY"], ["BLACK", "GREY"]])
    def test_order_with_different_scooter_color(self, color):
        payload = OrderData.new_order()
        payload["color"] = color

        with allure.step("Создать заказ с цветом(ами): {}".format(color if color else "без указания")):
            response = requests.post(f'{Url.BASE_URL}{Url.ORDER_URL}', json=payload)
        assert response.status_code == 201 and 'track' in response.json()

    @allure.title("Получение списка заказов")
    def test_orders(self):
        with allure.step("Запросить список заказов"):
            response = OrderMethods.get_order_list()
        assert response.status_code == 200 and 'orders' in response.json()
