import random
import string
from faker import Faker


class CourierData:

    @staticmethod
    def new_courier_data():
        def generate_random_string(length):
            letters = string.ascii_lowercase
            random_string = ''.join(random.choice(letters) for _ in range(length))
            return random_string

        login = generate_random_string(10)
        password = generate_random_string(10)
        first_name = generate_random_string(10)

        return {
            "login": login,
            "password": password,
            "firstName": first_name
        }


class OrderData:
    @staticmethod
    def new_order():
        """Фабрика данных заказа — свежие значения при каждом вызове."""
        fake = Faker()
        return {
            "firstName": fake.first_name(),
            "lastName": fake.last_name(),
            "address": fake.address(),
            "metroStation": random.randint(1, 10),
            "phone": fake.phone_number(),
            "rentTime": random.randint(1, 10),
            "deliveryDate": fake.date_between(start_date='today', end_date='+3d').isoformat(),
            "comment": fake.text(30),
        }
