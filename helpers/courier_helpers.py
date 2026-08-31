import allure
import requests
from faker import Faker

fake = Faker()


@allure.step("Генерация случайной строки")
def generate_random_string(length=10):
    return fake.password(length=length, special_chars=False, digits=False, upper_case=False, lower_case=True)


@allure.step("Генерация случайного логина")
def generate_random_login():
    return fake.user_name()


@allure.step("Генерация случайного пароля")
def generate_random_password():
    return fake.password(length=10, special_chars=False, digits=True, upper_case=True, lower_case=True)


@allure.step("Генерация случайного имени")
def generate_random_first_name():
    return fake.first_name()


@allure.step("Генерация данных курьера")
def generate_courier_data():
    return {
        "login": generate_random_login(),
        "password": generate_random_password(),
        "firstName": generate_random_first_name()
    }


@allure.step("Регистрация нового курьера и получение учетных данных")
def register_new_courier_and_return_login_password():
    """Регистрирует нового курьера и возвращает список из логина, пароля и имени"""
    login_pass = []
    
    login = generate_random_login()
    password = generate_random_password()
    first_name = generate_random_first_name()
    
    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }
    
    response = requests.post(
        'https://qa-scooter.praktikum-services.ru/api/v1/courier',
        data=payload
    )
    
    if response.status_code == 201:
        login_pass.append(login)
        login_pass.append(password)
        login_pass.append(first_name)
    
    return login_pass