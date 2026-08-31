import allure
import pytest
from generators.data_generators import generate_order_data


@allure.epic("Тестирование API заказов")
@allure.feature("Создание заказа")
class TestCreateOrder:
    
    @allure.title("Создание заказа с цветом BLACK")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_order_black_color(self, order_api):
        order_data = generate_order_data(["BLACK"])
        response = order_api.create_order(order_data)
        assert response.status_code == 201
        assert "track" in response.json()
        assert isinstance(response.json()["track"], int)
    
    @allure.title("Создание заказа с цветом GREY")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_order_grey_color(self, order_api):
        order_data = generate_order_data(["GREY"])
        response = order_api.create_order(order_data)
        assert response.status_code == 201
        assert "track" in response.json()
        assert isinstance(response.json()["track"], int)
    
    @allure.title("Создание заказа с двумя цветами")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_order_both_colors(self, order_api):
        order_data = generate_order_data(["BLACK", "GREY"])
        response = order_api.create_order(order_data)
        assert response.status_code == 201
        assert "track" in response.json()
        assert isinstance(response.json()["track"], int)
    
    @allure.title("Создание заказа без указания цвета (пустой массив)")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_order_no_color(self, order_api):
        order_data = generate_order_data([])
        response = order_api.create_order(order_data)
        assert response.status_code == 201
        assert "track" in response.json()
        assert isinstance(response.json()["track"], int)
    
    @allure.title("Создание заказа с цветом None (поле color = None)")
    @allure.severity(allure.severity_level.NORMAL)
    def test_create_order_color_none(self, order_api):
        """Проверяет создание заказа, когда color передан как None"""
        order_data = generate_order_data(None)
        response = order_api.create_order(order_data)
        assert response.status_code == 201
        assert "track" in response.json()
        assert isinstance(response.json()["track"], int)
    
    @allure.title("Создание заказа без поля color")
    @allure.severity(allure.severity_level.NORMAL)
    def test_create_order_without_color_field(self, order_api):
        """Проверяет создание заказа, когда поле color отсутствует в запросе"""
        order_data = generate_order_data()
        del order_data["color"]
        response = order_api.create_order(order_data)
        assert response.status_code == 201
        assert "track" in response.json()
        assert isinstance(response.json()["track"], int)
    
    @allure.title("Создание заказа с параметризацией цветов")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.parametrize("order_colors", [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ], indirect=True)
    def test_create_order_parametrized(self, order_api, order_colors):
        order_data = generate_order_data(order_colors)
        response = order_api.create_order(order_data)
        assert response.status_code == 201
        assert "track" in response.json()
        assert isinstance(response.json()["track"], int)


@allure.epic("Тестирование API заказов")
@allure.feature("Список заказов")
class TestGetOrders:
    
    @allure.title("Получение списка заказов")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_orders_list(self, order_api):
        response = order_api.get_orders()
        assert response.status_code == 200
        assert "orders" in response.json()
        assert isinstance(response.json()["orders"], list)