import allure
from courier_methods import CourierMethods
from generators import CourierData
from login_methods import LoginMethods


class TestLogins:
    @allure.title('Успешная авторизация курьера')
    def test_success_login(self, generate_courier_data):
        with allure.step('Создать курьера'):
            CourierMethods.create_new_courier(generate_courier_data[0])
            login = generate_courier_data[1]
            password = generate_courier_data[2]
        with allure.step('Авторизоваться с корректными данными'):
            login_response = LoginMethods.login(login, password)
        assert login_response.status_code == 200 and 'id' in login_response.json()

    @allure.title('Неуспешная авторизация с неверным логином')
    def test_no_login_with_invalid_login(self, generate_courier_data):
        with allure.step('Создать курьера'):
            CourierMethods.create_new_courier(generate_courier_data[0])
            login = generate_courier_data[1] + 'qwerty'
            password = generate_courier_data[2]
        with allure.step('Попытка авторизации'):
            login_response = LoginMethods.login(login, password)
        assert login_response.status_code == 404 and login_response.json() == {'code': 404, 'message': 'Учетная запись не найдена'}

    @allure.title('Неуспешная авторизация с неверным паролем')
    def test_no_login_with_invalid_password(self, generate_courier_data):
        with allure.step('Создать курьера'):
            CourierMethods.create_new_courier(generate_courier_data[0])
            login = generate_courier_data[1]
            password = generate_courier_data[2] + 'qwerty'
        with allure.step('Попытка авторизации'):
            login_response = LoginMethods.login(login, password)
        assert login_response.status_code == 404 and login_response.json() == {'code': 404, 'message': 'Учетная запись не найдена'}

    @allure.title('Неуспешная авторизация без логина')
    def test_no_login_without_login(self, generate_courier_data):
        with allure.step('Создать курьера'):
            CourierMethods.create_new_courier(generate_courier_data[0])
            login = ''
            password = generate_courier_data[2]
        with allure.step('Попытка авторизации'):
            login_response = LoginMethods.login(login, password)
        assert login_response.status_code == 400 and login_response.json() == {'code': 400, 'message': 'Недостаточно данных для входа'}

    @allure.title('Неуспешная авторизация без пароля')
    def test_no_login_without_password(self, generate_courier_data):
        with allure.step('Создать курьера'):
            CourierMethods.create_new_courier(generate_courier_data[0])
            login = generate_courier_data[1]
            password = ''
        with allure.step('Попытка авторизации'):
            login_response = LoginMethods.login(login, password)
        assert login_response.status_code == 400 and login_response.json() == {'code': 400, 'message': 'Недостаточно данных для входа'}

    @allure.title('Неуспешная авторизация под несуществующим пользователем')
    def test_no_login_with_nonexistent_data(self):
        with allure.step('Сгенерировать логин и пароль без регистрации'):
            nonexistent_courier = CourierData.new_courier_data()
            login = nonexistent_courier['login']
            password = nonexistent_courier['password']
        with allure.step('Попытка авторизации'):
            login_response = LoginMethods.login(login, password)
        assert login_response.status_code == 404 and login_response.json() == {'code': 404, 'message': 'Учетная запись не найдена'}
