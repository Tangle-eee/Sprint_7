import requests

from data import Url

DEFAULT_TIMEOUT = 15


class LoginMethods:
    @staticmethod
    def login(login, password):
        payload = {"login": login, "password": password}
        return requests.post(
            f"{Url.BASE_URL}{Url.LOGIN_COURIER_URL}",
            json=payload,
            timeout=DEFAULT_TIMEOUT,
        )

    @staticmethod
    def get_courier_id(login, password):
        payload = {"login": login, "password": password}
        response = requests.post(
            f"{Url.BASE_URL}{Url.LOGIN_COURIER_URL}",
            json=payload,
            timeout=DEFAULT_TIMEOUT,
        )
        response.raise_for_status()
        data = response.json()
        if "id" not in data:
            raise KeyError(f"В ответе нет id: {data}")
        return data["id"]
