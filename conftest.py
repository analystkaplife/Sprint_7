import pytest
import requests
from data.urls import Urls
from api.courier_api import CourierAPI
from api.order_api import OrderAPI
from generators.data_generators import generate_courier_data, generate_order_data
from helpers.courier_helpers import register_new_courier_and_return_login_password


@pytest.fixture
def courier_api():
    """Фикстура для работы с API курьеров"""
    return CourierAPI(Urls.BASE_URL)


@pytest.fixture
def order_api():
    """Фикстура для работы с API заказов"""
    return OrderAPI(Urls.BASE_URL)


@pytest.fixture
def new_courier_data():
    """Генерирует данные для нового курьера"""
    return generate_courier_data()


@pytest.fixture
def courier_credentials(courier_api):
    """
    Создает курьера, возвращает его данные и ID.
    Автоматически удаляет курьера после теста.
    """
    data = generate_courier_data()
    
    # Создание курьера
    response = courier_api.create_courier(
        data["login"],
        data["password"],
        data["firstName"]
    )
    
    if response.status_code != 201:
        raise AssertionError(f"Не удалось создать курьера: {response.text}")
    
    # Получение ID через логин
    login_response = courier_api.login_courier(data["login"], data["password"])
    if login_response.status_code != 200:
        raise AssertionError(f"Не удалось авторизовать курьера: {login_response.text}")
    
    courier_id = login_response.json().get("id")
    credentials = {
        "login": data["login"],
        "password": data["password"],
        "firstName": data["firstName"],
        "id": courier_id
    }
    
    yield credentials
    
    # Очистка после теста
    courier_api.delete_courier(courier_id)


@pytest.fixture
def created_order(order_api):
    """
    Создает заказ, возвращает его данные.
    Автоматически отменяет заказ после теста.
    """
    order_data = generate_order_data()
    response = order_api.create_order(order_data)
    
    if response.status_code != 201:
        raise AssertionError(f"Не удалось создать заказ: {response.text}")
    
    track = response.json().get("track")
    order_data["track"] = track
    
    yield order_data
    
    # Очистка после теста
    order_api.cancel_order(track)


@pytest.fixture
def order_colors(request):
    """Фикстура для параметризации цветов заказа"""
    return getattr(request, 'param', [])