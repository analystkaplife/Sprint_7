import allure
import pytest
from data.messages import ResponseMessages


@allure.epic("Тестирование API курьеров")
@allure.feature("Логин курьера")
class TestLoginCourier:

    @allure.title("Успешная авторизация курьера")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_login_success(self, courier_api, courier_credentials):
        response = courier_api.login_courier(
            courier_credentials["login"],
            courier_credentials["password"]
        )
        assert response.status_code == 200
        assert "id" in response.json()
        assert isinstance(response.json()["id"], int)

    @allure.title("Авторизация без логина")
    @allure.severity(allure.severity_level.NORMAL)
    def test_login_missing_login(self, courier_api, courier_credentials):
        response = courier_api.login_courier("", courier_credentials["password"])
        assert response.status_code == 400
        assert response.json().get("message") == ResponseMessages.LOGIN_MISSING_FIELDS

    @allure.title("Авторизация без пароля")
    @allure.severity(allure.severity_level.NORMAL)
    def test_login_missing_password(self, courier_api, courier_credentials):
        response = courier_api.login_courier(courier_credentials["login"], "")
        assert response.status_code == 400
        assert response.json().get("message") == ResponseMessages.LOGIN_MISSING_FIELDS

    @allure.title("Авторизация с неверным логином")
    @allure.severity(allure.severity_level.NORMAL)
    def test_login_invalid_login(self, courier_api, courier_credentials):
        response = courier_api.login_courier("invalid_login", courier_credentials["password"])
        assert response.status_code == 404
        assert response.json().get("message") == ResponseMessages.ACCOUNT_NOT_FOUND

    @allure.title("Авторизация с неверным паролем")
    @allure.severity(allure.severity_level.NORMAL)
    def test_login_invalid_password(self, courier_api, courier_credentials):
        response = courier_api.login_courier(courier_credentials["login"], "invalid_password")
        assert response.status_code == 404
        assert response.json().get("message") == ResponseMessages.ACCOUNT_NOT_FOUND

    @allure.title("Авторизация несуществующего пользователя")
    @allure.severity(allure.severity_level.NORMAL)
    def test_login_non_existent_user(self, courier_api):
        response = courier_api.login_courier("non_existent_login", "non_existent_password")
        assert response.status_code == 404
        assert response.json().get("message") == ResponseMessages.ACCOUNT_NOT_FOUND