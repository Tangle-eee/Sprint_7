import allure

from additional_task_methods import DeleteCourier, Orders
from courier_methods import CourierMethods
from login_methods import LoginMethods


class TestsAdditionalTask:
    @allure.title('Удаление существующего курьера')
    def test_delete_existant_courier(self, generate_courier_for_deleting):
        with allure.step('Создать нового курьера'):
            CourierMethods.create_new_courier(generate_courier_for_deleting[0])
            login = generate_courier_for_deleting[1]
            password = generate_courier_for_deleting[2]
        with allure.step('Получить id курьера'):
            courier_id = LoginMethods.get_courier_id(login, password)
        with allure.step('Удалить курьера'):
            delete_courier = CourierMethods.delete_courier(courier_id)
        assert delete_courier.status_code == 200 and delete_courier.json() == {"ok": True}

    @allure.title('Неуспешное удаление курьера без id')
    def test_unsuccessful_delete_courier_without_id(self):
        response = DeleteCourier.unsuccessful_delete_courier_with_no_id()
        assert response.status_code == 404 and response.json() == {'code': 404, 'message': 'Not Found.'}

    @allure.title('Неуспешное удаление курьера с невалидным id')
    def test_unsuccessful_delete_courier_with_invalid_id(self):
        response = DeleteCourier.unsuccessful_delete_courier_with_invalid_id()
        assert response.status_code == 404 and response.json() == {'code': 404, 'message': 'Курьера с таким id нет.'}

    @allure.title('Принятие заказа')
    def test_successful_accept_order(self, generate_courier_data):
        with allure.step('Создать нового курьера'):
            CourierMethods.create_new_courier(generate_courier_data[0])
            login = generate_courier_data[1]
            password = generate_courier_data[2]
        with allure.step('Получить id курьера'):
            courier_id = LoginMethods.get_courier_id(login, password)
        with allure.step('Получить трек-номер'):
            track_number = Orders.create_new_order_and_get_track_number()
        with allure.step('Получить id заказа'):
            order_id = Orders.get_order_id_number(track_number)
        with allure.step('Принять заказ'):
            response = Orders.take_order_acception(order_id, courier_id)
        assert response.status_code == 200 and response.json() == {'ok': True}

    @allure.title('Отклонение заказа без id курьера')
    def test_rejection_order_without_courier_id(self):
        with allure.step('Получить трек-номер'):
            track_number = Orders.create_new_order_and_get_track_number()
        with allure.step('Получить id заказа'):
            order_id = Orders.get_order_id_number(track_number)
        with allure.step('Отклонить заказ'):
            response = Orders.reject_order_without_courier_id(order_id)
        assert response.status_code == 400 and response.json() == {'code': 400, 'message': 'Недостаточно данных для поиска'}

    @allure.title('Отклонение заказа с невалидным id курьера')
    def test_rejection_order_with_invalid_courier_id(self):
        with allure.step('Получить трек-номер'):
            track_number = Orders.create_new_order_and_get_track_number()
        with allure.step('Получить id заказа'):
            order_id = Orders.get_order_id_number(track_number)
        with allure.step('Отклонить заказ'):
            response = Orders.reject_order_with_invalid_courier_id(order_id)
        assert response.status_code == 404 and response.json() == {'code': 404, "message": "Курьера с таким id не существует"}

    @allure.title('Отклонение заказа без id заказа')
    def test_rejection_order_without_order_id(self, generate_courier_data):
        with allure.step('Создать нового курьера'):
            CourierMethods.create_new_courier(generate_courier_data[0])
            login = generate_courier_data[1]
            password = generate_courier_data[2]
        with allure.step('Получить id курьера'):
            courier_id = LoginMethods.get_courier_id(login, password)
        with allure.step('Отклонить заказ'):
            response = Orders.reject_order_without_order_id(courier_id)
        assert response.status_code == 404 and response.json() == {'code': 404, "message": "Not Found."}

    @allure.title('Отклонение заказа с невалидным id заказа')
    def test_rejection_order_with_invalid_order_id(self, generate_courier_data):
        with allure.step('Создать нового курьера'):
            CourierMethods.create_new_courier(generate_courier_data[0])
            login = generate_courier_data[1]
            password = generate_courier_data[2]
        with allure.step('Получить id курьера'):
            courier_id = LoginMethods.get_courier_id(login, password)
        with allure.step('Отклонить заказ'):
            response = Orders.reject_order_with_invalid_order_id(courier_id)
        assert response.status_code == 404 and response.json() == {'code': 404, "message": "Заказа с таким id не существует"}

    @allure.title('Получение заказа по трек-номеру')
    def test_get_order_by_track_number(self):
        with allure.step('Получить трек-номер'):
            track_number = Orders.create_new_order_and_get_track_number()
        with allure.step('Получить данные заказа'):
            response = Orders.get_order_by_track_number(track_number)
        assert response.status_code == 200 and response.json()['order']['track'] == track_number

    @allure.title('Невозможно получить заказ без трек-номера')
    def test_no_order_without_track_number(self):
        with allure.step('Попытка получить заказ'):
            response = Orders.reject_order_without_track_number()
        assert response.status_code == 400 and response.json() == {'code': 400, "message": "Недостаточно данных для поиска"}

    @allure.title('Невозможно получить заказ с неверным трек-номером')
    def test_no_order_with_invalid_track_number(self):
        with allure.step('Попытка получить заказ'):
            response = Orders.reject_order_with_invalid_track_number()
        assert response.status_code == 404 and response.json() == {'code': 404, "message": "Заказ не найден"}
