from faker import Faker
import random

fake = Faker()


def generate_random_string(length=10):
    """Генерирует случайную строку из букв нижнего регистра"""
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


def generate_order_data(color=None):
    """Генерирует данные для создания заказа"""
    # Список возможных имён для заказа
    first_names = ["Алексей", "Мария", "Иван", "Елена", "Дмитрий", "Анна"]
    last_names = ["Иванов", "Петров", "Сидоров", "Смирнова", "Кузнецов", "Попов"]
    addresses = ["ул. Ленина, 10", "пр. Мира, 25", "ул. Пушкина, 5", "пр. Гагарина, 15"]
    metro_stations = ["Парк культуры", "Сокольники", "Киевская", "Арбатская", "Новослободская"]
    phones = ["+79111234567", "+79229876543", "+79031234567", "+79349876543"]
    
    order_data = {
        "firstName": random.choice(first_names),
        "lastName": random.choice(last_names),
        "address": random.choice(addresses),
        "metroStation": random.randint(1, 200),
        "phone": random.choice(phones),
        "rentTime": random.randint(1, 7),
        "deliveryDate": f"2026-{random.randint(1, 12):02d}-{random.randint(1, 28):02d}",
        "comment": "Тестовый заказ",
        "color": color if color is not None else []
    }
    return order_data