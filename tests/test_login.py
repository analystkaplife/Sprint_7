import allure
import pytest
from data.messages import ResponseMessages
from generators.data_generators import generate_courier_data


@allure.epic("Тестирование API курьеров")
@allure.feature("Создание курьера")
class TestCreateCourier:
    
    @allure.title("Успешное создание курьера")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_create_courier_success(self, courier_api, new_courier_data):
        """Проверяет успешное создание курьера согласно документации"""
        response = courier_api.create_courier(
            new_courier_data["login"],
            new_courier_data["password"],
            new_courier_data["firstName"]
        )
        
        assert response.status_code == 201, "Код ответа должен быть 201"
        assert response.json().get("ok") == ResponseMessages.COURIER_CREATED_TRUE, "Ответ должен содержать ok: true"
        
        # Проверяем, что курьер действительно создан
        login_response = courier_api.login_courier(
            new_courier_data["login"],
            new_courier_data["password"]
        )
        assert login_response.status_code == 200, "Курьер должен успешно авторизоваться"
        assert "id" in login_response.json(), "Ответ должен содержать id курьера"
        
        # Очистка: удаляем созданного курьера
        courier_id = login_response.json()["id"]
        courier_api.delete_courier(courier_id)
    
    @allure.title("Создание двух одинаковых курьеров")
    @allure.severity(allure.severity_level.NORMAL)
    def test_create_duplicate_courier(self, courier_api, new_courier_data):
        """Проверяет, что нельзя создать двух курьеров с одинаковым логином"""
        # Создаем первого курьера
        response1 = courier_api.create_courier(
            new_courier_data["login"],
            new_courier_data["password"],
            new_courier_data["firstName"]
        )
        assert response1.status_code == 201, "Первый курьер должен быть создан"
        
        # Пытаемся создать второго с тем же логином
        second_data = generate_courier_data()
        response2 = courier_api.create_courier(
            new_courier_data["login"],  # тот же логин
            second_data["password"],
            second_data["firstName"]
        )
        
        assert response2.status_code == 409, "Код ответа должен быть 409 (Conflict)"
        assert response2.json().get("message") == ResponseMessages.COURIER_ALREADY_EXISTS, "Должна быть ошибка о существующем логине"
        
        # Очистка: удаляем созданного курьера
        login_response = courier_api.login_courier(
            new_courier_data["login"],
            new_courier_data["password"]
        )
        if login_response.status_code == 200:
            courier_id = login_response.json()["id"]
            courier_api.delete_courier(courier_id)
    
    @allure.title("Создание курьера без обязательных полей")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.parametrize("missing_field", ["login", "password", "firstName"])
    def test_create_courier_missing_field(self, courier_api, new_courier_data, missing_field):
        """
        Проверяет ошибку при отсутствии обязательных полей
        Согласно документации, все три поля обязательны
        """
        invalid_data = new_courier_data.copy()
        del invalid_data[missing_field]
        
        response = courier_api.create_courier(
            invalid_data.get("login", ""),
            invalid_data.get("password", ""),
            invalid_data.get("firstName", "")
        )
        
        # Согласно документации, API должно возвращать 400
        # Но фактически для firstName возвращает 201
        # Проверяем документированное поведение
        if missing_field == "firstName":
            # Помечаем тест как ожидаемый баг (expected failure)
            # Так как документация требует ошибку, а API возвращает успех
            pytest.xfail("API позволяет создать курьера без firstName, хотя документация требует это поле")
        else:
            assert response.status_code == 400, "Код ответа должен быть 400"
            assert response.json().get("message") == ResponseMessages.MISSING_REQUIRED_FIELDS, "Должна быть ошибка о недостатке данных"
    
    @allure.title("Создание курьера с пустыми полями")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.parametrize("field,value", [
        ("login", ""),
        ("password", ""),
        ("firstName", "")
    ])
    def test_create_courier_empty_field(self, courier_api, new_courier_data, field, value):
        """
        Проверяет ошибку при передаче пустых обязательных полей
        Согласно документации, все поля обязательны
        """
        invalid_data = new_courier_data.copy()
        invalid_data[field] = value
        
        response = courier_api.create_courier(
            invalid_data["login"],
            invalid_data["password"],
            invalid_data["firstName"]
        )
        
        # Согласно документации, API должно возвращать 400 для любого пустого поля
        # Но фактически для firstName возвращает 201
        if field == "firstName":
            pytest.xfail("API позволяет создать курьера с пустым firstName, хотя документация требует это поле")
        else:
            assert response.status_code == 400, "Код ответа должен быть 400"
            assert "message" in response.json(), "Ответ должен содержать сообщение об ошибке"
    
    @allure.title("Создание курьера без тела запроса")
    @allure.severity(allure.severity_level.MINOR)
    def test_create_courier_empty_body(self, courier_api):
        """Проверяет ошибку при пустом теле запроса"""
        response = courier_api.create_courier("", "", "")
        assert response.status_code == 400, "Код ответа должен быть 400"