import requests
from data import Url

DEFAULT_TIMEOUT = 15


class OrderMethods:
    @staticmethod
    def get_order_list():
        return requests.get(
            f'{Url.BASE_URL}{Url.ORDER_URL}',
            timeout=DEFAULT_TIMEOUT
        )
