import requests

from data import Url
from generators import OrderData


DEFAULT_TIMEOUT = 15


class DeleteCourier:
    @staticmethod
    def unsuccessful_delete_courier_with_no_id():
        return requests.delete(
            f'{Url.BASE_URL}{Url.COURIER_URL}/',
            timeout=DEFAULT_TIMEOUT
        )

    @staticmethod
    def unsuccessful_delete_courier_with_invalid_id():
        courier_id = '9830983'
        return requests.delete(
            f'{Url.BASE_URL}{Url.COURIER_URL}/{courier_id}',
            timeout=DEFAULT_TIMEOUT
        )


class Orders:
    @staticmethod
    def create_new_order_and_get_track_number():
        payload = OrderData.new_order()
        payload["color"] = []
        response = requests.post(
            f'{Url.BASE_URL}{Url.ORDER_URL}',
            json=payload,
            timeout=DEFAULT_TIMEOUT
        )
        response.raise_for_status()
        return response.json()['track']

    @staticmethod
    def get_order_id_number(track_number):
        order_response = requests.get(
            f'{Url.BASE_URL}{Url.TRACK_NUMBER_URL}{track_number}',
            timeout=DEFAULT_TIMEOUT
        )
        order_response.raise_for_status()
        return order_response.json()['order']['id']

    @staticmethod
    def take_order_acception(order_id, courier_id):
        return requests.put(
            f'{Url.BASE_URL}{Url.ORDER_ACCEPT_URL}{order_id}{Url.COURIER_ID_PARAMS_URL}{courier_id}',
            timeout=DEFAULT_TIMEOUT
        )

    @staticmethod
    def reject_order_without_courier_id(order_id):
        return requests.put(
            f'{Url.BASE_URL}{Url.ORDER_ACCEPT_URL}{order_id}{Url.COURIER_ID_PARAMS_URL}',
            timeout=DEFAULT_TIMEOUT
        )

    @staticmethod
    def reject_order_with_invalid_courier_id(order_id):
        courier_id = '673493985'
        return requests.put(
            f'{Url.BASE_URL}{Url.ORDER_ACCEPT_URL}{order_id}{Url.COURIER_ID_PARAMS_URL}{courier_id}',
            timeout=DEFAULT_TIMEOUT
        )

    @staticmethod
    def reject_order_without_order_id(courier_id):
        return requests.put(
            f'{Url.BASE_URL}{Url.ORDER_ACCEPT_URL}{Url.COURIER_ID_PARAMS_URL}{courier_id}',
            timeout=DEFAULT_TIMEOUT
        )

    @staticmethod
    def reject_order_with_invalid_order_id(courier_id):
        order_id = '8943249'
        return requests.put(
            f'{Url.BASE_URL}{Url.ORDER_ACCEPT_URL}{order_id}{Url.COURIER_ID_PARAMS_URL}{courier_id}',
            timeout=DEFAULT_TIMEOUT
        )

    @staticmethod
    def get_order_by_track_number(track_number):
        return requests.get(
            f'{Url.BASE_URL}{Url.TRACK_NUMBER_URL}{track_number}',
            timeout=DEFAULT_TIMEOUT
        )

    @staticmethod
    def reject_order_without_track_number():
        return requests.get(
            f'{Url.BASE_URL}{Url.TRACK_NUMBER_URL}',
            timeout=DEFAULT_TIMEOUT
        )

    @staticmethod
    def reject_order_with_invalid_track_number():
        track_number = '42424556'
        return requests.get(
            f'{Url.BASE_URL}{Url.TRACK_NUMBER_URL}{track_number}',
            timeout=DEFAULT_TIMEOUT
        )
