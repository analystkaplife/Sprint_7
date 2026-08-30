import requests
import allure


class BaseAPI:
    """Базовый класс для API-запросов"""
    
    def __init__(self, base_url):
        self.base_url = base_url
    
    def _make_request(self, method, endpoint, **kwargs):
        """Универсальный метод для выполнения запросов"""
        url = f"{self.base_url}{endpoint}"
        
        with allure.step(f"{method.upper()} {endpoint}"):
            if method.lower() == 'get':
                response = requests.get(url, **kwargs)
            elif method.lower() == 'post':
                response = requests.post(url, **kwargs)
            elif method.lower() == 'put':
                response = requests.put(url, **kwargs)
            elif method.lower() == 'delete':
                response = requests.delete(url, **kwargs)
            else:
                raise ValueError(f"Unsupported method: {method}")
            
            allure.attach(
                str(response.request.body) if response.request.body else "No body",
                name="Request Body",
                attachment_type=allure.attachment_type.TEXT
            )
            allure.attach(
                response.text,
                name="Response Body",
                attachment_type=allure.attachment_type.JSON
            )
            
            return response