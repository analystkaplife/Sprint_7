import pytest
import requests
from data.urls import Urls
from api.courier_api import CourierAPI
from api.order_api import OrderAPI
from generators.data_generators import generate_courier_data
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
def created_courier(courier_api):
    """Создает курьера и возвращает его данные с ID"""
    data = generate_courier_data()
    response = courier_api.create_courier(
        data["login"],
        data["password"],
        data["firstName"]
    )
    
    if response.status_code == 201:
        # Авторизуемся для получения ID
        login_response = courier_api.login_courier(data["login"], data["password"])
        if login_response.status_code == 200:
            courier_id = login_response.json().get("id")
            data["id"] = courier_id
            yield data
            # После теста удаляем курьера
            courier_api.delete_courier(courier_id)
        else:
            yield data
    else:
        yield None


@pytest.fixture
def courier_credentials():
    """Регистрирует нового курьера и возвращает его логин, пароль и ID"""
    login_pass = register_new_courier_and_return_login_password()
    if login_pass:
        courier_api = CourierAPI(Urls.BASE_URL)
        login_response = courier_api.login_courier(login_pass[0], login_pass[1])
        if login_response.status_code == 200:
            courier_id = login_response.json().get("id")
            return {
                "login": login_pass[0],
                "password": login_pass[1],
                "firstName": login_pass[2],
                "id": courier_id
            }
    return None


@pytest.fixture
def created_order(order_api):
    """Создает заказ и возвращает его данные"""
    from generators.data_generators import generate_order_data
    
    order_data = generate_order_data()
    response = order_api.create_order(order_data)
    
    if response.status_code == 201:
        track = response.json().get("track")
        order_data["track"] = track
        yield order_data
        # После теста отменяем заказ
        order_api.cancel_order(track)
    else:
        yield None


@pytest.fixture
def order_colors(request):
    """Фикстура для параметризации цветов заказа"""
    colors = getattr(request, 'param', [])
    return colors