import allure
import pytest
from data.messages import ResponseMessages
from generators.data_generators import generate_order_data


@allure.epic("Тестирование API заказов")
@allure.feature("Создание заказа")
class TestCreateOrder:
    
    @allure.title("Создание заказа с цветом BLACK")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_order_black_color(self, order_api):
        """Проверяет создание заказа с цветом BLACK"""
        order_data = generate_order_data(["BLACK"])
        response = order_api.create_order(order_data)
        
        assert response.status_code == 201, "Код ответа должен быть 201"
        assert "track" in response.json(), "Ответ должен содержать track"
        assert isinstance(response.json()["track"], int), "track должен быть числом"
    
    @allure.title("Создание заказа с цветом GREY")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_order_grey_color(self, order_api):
        """Проверяет создание заказа с цветом GREY"""
        order_data = generate_order_data(["GREY"])
        response = order_api.create_order(order_data)
        
        assert response.status_code == 201, "Код ответа должен быть 201"
        assert "track" in response.json(), "Ответ должен содержать track"
        assert isinstance(response.json()["track"], int), "track должен быть числом"
    
    @allure.title("Создание заказа с двумя цветами")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_order_both_colors(self, order_api):
        """Проверяет создание заказа с цветами BLACK и GREY"""
        order_data = generate_order_data(["BLACK", "GREY"])
        response = order_api.create_order(order_data)
        
        assert response.status_code == 201, "Код ответа должен быть 201"
        assert "track" in response.json(), "Ответ должен содержать track"
        assert isinstance(response.json()["track"], int), "track должен быть числом"
    
    @allure.title("Создание заказа без указания цвета")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_order_no_color(self, order_api):
        """Проверяет создание заказа без указания цвета"""
        order_data = generate_order_data([])
        response = order_api.create_order(order_data)
        
        assert response.status_code == 201, "Код ответа должен быть 201"
        assert "track" in response.json(), "Ответ должен содержать track"
        assert isinstance(response.json()["track"], int), "track должен быть числом"
    
    @allure.title("Создание заказа без указания цвета (None)")
    @allure.severity(allure.severity_level.NORMAL)
    def test_create_order_color_none(self, order_api):
        """Проверяет создание заказа, когда цвет вообще не указан в запросе"""
        order_data = generate_order_data()
        # Удаляем поле color
        if "color" in order_data:
            del order_data["color"]
        
        response = order_api.create_order(order_data)
        
        assert response.status_code == 201, "Код ответа должен быть 201"
        assert "track" in response.json(), "Ответ должен содержать track"
    
    @allure.title("Создание заказа с параметризацией цветов")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.parametrize("order_colors", [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ], indirect=True)
    def test_create_order_parametrized(self, order_api, order_colors):
        """Параметризованный тест создания заказа с разными вариантами цветов"""
        order_data = generate_order_data(order_colors)
        response = order_api.create_order(order_data)
        
        assert response.status_code == 201, f"Код ответа должен быть 201 для цветов {order_colors}"
        assert "track" in response.json(), f"Ответ должен содержать track для цветов {order_colors}"
        assert isinstance(response.json()["track"], int), "track должен быть числом"


@allure.epic("Тестирование API заказов")
@allure.feature("Список заказов")
class TestGetOrders:
    
    @allure.title("Получение списка заказов")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_orders_list(self, order_api):
        """Проверяет, что в тело ответа возвращается список заказов"""
        response = order_api.get_orders()
        
        assert response.status_code == 200, "Код ответа должен быть 200"
        assert "orders" in response.json(), "Ответ должен содержать поле orders"
        assert isinstance(response.json()["orders"], list), "orders должен быть списком"
        
        # Проверяем, что в списке есть объекты с ожидаемыми полями
        if len(response.json()["orders"]) > 0:
            order = response.json()["orders"][0]
            expected_fields = ["id", "status", "createdAt", "updatedAt"]
            for field in expected_fields:
                assert field in order, f"Заказ должен содержать поле {field}"