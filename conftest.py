import pytest
from data.urls import Urls
from api.courier_api import CourierAPI
from api.order_api import OrderAPI
from generators.data_generators import generate_courier_data, generate_order_data


@pytest.fixture
def courier_api():
    return CourierAPI(Urls.BASE_URL)


@pytest.fixture
def order_api():
    return OrderAPI(Urls.BASE_URL)


@pytest.fixture
def new_courier_data():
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
    # Фикстура не проверяет статус-код — это делает тест
    # Если создание не удалось, тест получит response с ошибкой
    
    # Получение ID через логин
    login_response = courier_api.login_courier(data["login"], data["password"])
    
    # Сохраняем ID если авторизация успешна
    courier_id = None
    if login_response.status_code == 200:
        courier_id = login_response.json().get("id")
    
    credentials = {
        "login": data["login"],
        "password": data["password"],
        "firstName": data["firstName"],
        "id": courier_id,
        "create_response": response,
        "login_response": login_response
    }
    
    yield credentials
    
    # Очистка после теста
    if courier_id:
        courier_api.delete_courier(courier_id)


@pytest.fixture
def created_order(order_api):
    """
    Создает заказ, возвращает его данные.
    Автоматически отменяет заказ после теста.
    """
    order_data = generate_order_data()
    response = order_api.create_order(order_data)
    
    track = response.json().get("track") if response.status_code == 201 else None
    order_data["track"] = track
    order_data["create_response"] = response
    
    yield order_data
    
    # Очистка после теста
    if track:
        order_api.cancel_order(track)


@pytest.fixture
def order_colors(request):
    return getattr(request, 'param', [])