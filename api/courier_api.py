import allure
from api.base_api import BaseAPI


class CourierAPI(BaseAPI):
    """Класс для работы с API курьеров"""
    
    def __init__(self, base_url):
        super().__init__(base_url)
        self.endpoint_create = '/api/v1/courier'
        self.endpoint_login = '/api/v1/courier/login'
    
    @allure.step("Создание курьера")
    def create_courier(self, login, password, first_name):
        """Создание нового курьера"""
        payload = {
            "login": login,
            "password": password,
            "firstName": first_name
        }
        return self._make_request('post', self.endpoint_create, json=payload)
    
    @allure.step("Логин курьера")
    def login_courier(self, login, password):
        """Авторизация курьера"""
        payload = {
            "login": login,
            "password": password
        }
        return self._make_request('post', self.endpoint_login, json=payload)
    
    @allure.step("Удаление курьера")
    def delete_courier(self, courier_id):
        """Удаление курьера по ID"""
        endpoint = f'/api/v1/courier/{courier_id}'
        return self._make_request('delete', endpoint)