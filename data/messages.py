class ResponseMessages:
    """Ожидаемые сообщения в ответах API"""
    COURIER_CREATED_SUCCESS = "ok"
    COURIER_CREATED_TRUE = True
    LOGIN_SUCCESS = "id"
    COURIER_ALREADY_EXISTS = "Этот логин уже используется. Попробуйте другой."
    MISSING_REQUIRED_FIELDS = "Недостаточно данных для создания учетной записи"
    LOGIN_MISSING_FIELDS = "Недостаточно данных для входа"
    ACCOUNT_NOT_FOUND = "Учетная запись не найдена"
    INVALID_CREDENTIALS = "Неверный логин или пароль"