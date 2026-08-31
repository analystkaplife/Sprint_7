import allure
import pytest
from data.messages import ResponseMessages
from generators.data_generators import generate_courier_data


@allure.epic("Тестирование API курьеров")
@allure.feature("Создание курьера")
class TestCreateCourier:
    
    @allure.title("Успешное создание курьера")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_courier_success(self, courier_api, courier_credentials):
        """Проверяет успешное создание курьера"""
        response = courier_api.login_courier(
            courier_credentials["login"],
            courier_credentials["password"]
        )
        assert response.status_code == 200
        assert "id" in response.json()
        assert response.json()["id"] == courier_credentials["id"]
    
    @allure.title("Создание двух одинаковых курьеров")
    @allure.severity(allure.severity_level.NORMAL)
    def test_create_duplicate_courier(self, courier_api, courier_credentials):
        """Проверяет, что нельзя создать двух курьеров с одинаковым логином."""
        second_data = generate_courier_data()
        response = courier_api.create_courier(
            courier_credentials["login"],
            second_data["password"],
            second_data["firstName"]
        )
        
        assert response.status_code == 409
        assert response.json().get("message") == ResponseMessages.COURIER_ALREADY_EXISTS
    
    @allure.title("Создание курьера без обязательных полей")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.parametrize("missing_field", ["login", "password", "firstName"])
    def test_create_courier_missing_field(self, courier_api, new_courier_data, missing_field):
        """Проверяет ошибку при отсутствии обязательных полей"""
        invalid_data = new_courier_data.copy()
        del invalid_data[missing_field]
        
        response = courier_api.create_courier(
            invalid_data.get("login", ""),
            invalid_data.get("password", ""),
            invalid_data.get("firstName", "")
        )
        
        assert response.status_code == 400
        assert response.json().get("message") == ResponseMessages.MISSING_REQUIRED_FIELDS
    
    @allure.title("Создание курьера с пустыми полями")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.parametrize("field,value", [
        ("login", ""),
        ("password", ""),
        ("firstName", "")
    ])
    def test_create_courier_empty_field(self, courier_api, new_courier_data, field, value):
        """Проверяет ошибку при передаче пустых обязательных полей"""
        invalid_data = new_courier_data.copy()
        invalid_data[field] = value
        
        response = courier_api.create_courier(
            invalid_data["login"],
            invalid_data["password"],
            invalid_data["firstName"]
        )
        
        assert response.status_code == 400
        assert "message" in response.json()
    
    @allure.title("Создание курьера без тела запроса")
    @allure.severity(allure.severity_level.MINOR)
    def test_create_courier_empty_body(self, courier_api):
        """Проверяет ошибку при пустом теле запроса"""
        response = courier_api.create_courier("", "", "")
        assert response.status_code == 400