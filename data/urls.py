class Urls:
    """URL-адреса для API Яндекс Самокат"""
    BASE_URL = 'https://qa-scooter.praktikum-services.ru'
    
    # Эндпоинты для курьеров
    COURIER_CREATE = '/api/v1/courier'
    COURIER_LOGIN = '/api/v1/courier/login'
    COURIER_DELETE = '/api/v1/courier/{courier_id}'
    
    # Эндпоинты для заказов
    ORDER_CREATE = '/api/v1/orders'
    ORDER_LIST = '/api/v1/orders'
    ORDER_GET_BY_TRACK = '/api/v1/orders/track'
    ORDER_ACCEPT = '/api/v1/orders/accept/{order_id}'
    ORDER_CANCEL = '/api/v1/orders/cancel'
    ORDER_FINISH = '/api/v1/orders/finish/{order_id}'
    ORDER_GET_BY_ID = '/api/v1/orders/{order_id}'