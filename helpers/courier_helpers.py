import requests
from faker import Faker

fake = Faker()


def generate_random_string(length=10):
    """
    Генерирует случайную строку из букв нижнего регистра
    Используется для обратной совместимости
    """
    return fake.password(length=length, special_chars=False, digits=False, upper_case=False, lower_case=True)


def generate_random_login():
    """Генерирует случайный логин"""
    return fake.user_name()


def generate_random_password():
    """Генерирует случайный пароль"""
    return fake.password(length=10, special_chars=False, digits=True, upper_case=True, lower_case=True)


def generate_random_first_name():
    """Генерирует случайное имя"""
    return fake.first_name()


def generate_courier_data():
    """Генерирует данные для создания курьера"""
    return {
        "login": generate_random_login(),
        "password": generate_random_password(),
        "firstName": generate_random_first_name()
    }


def register_new_courier_and_return_login_password():
    """
    Регистрирует нового курьера и возвращает список из логина, пароля и имени
    Если регистрация не удалась, возвращает пустой список
    """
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