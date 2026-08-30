import allure
from api.base_api import BaseAPI


class OrderAPI(BaseAPI):
    """Класс для работы с API заказов"""
    
    def __init__(self, base_url):
        super().__init__(base_url)
        self.endpoint_create = '/api/v1/orders'
        self.endpoint_list = '/api/v1/orders'
    
    @allure.step("Создание заказа")
    def create_order(self, order_data):
        """Создание нового заказа"""
        return self._make_request('post', self.endpoint_create, json=order_data)
    
    @allure.step("Получение списка заказов")
    def get_orders(self, params=None):
        """Получение списка заказов"""
        return self._make_request('get', self.endpoint_list, params=params)
    
    @allure.step("Получение заказа по треку")
    def get_order_by_track(self, track):
        """Получение заказа по номеру трека"""
        endpoint = f'/api/v1/orders/track?t={track}'
        return self._make_request('get', endpoint)
    
    @allure.step("Отмена заказа")
    def cancel_order(self, track):
        """Отмена заказа по номеру трека"""
        payload = {"track": track}
        endpoint = '/api/v1/orders/cancel'
        return self._make_request('put', endpoint, json=payload)