from requests import Response

def assert_status_code(response: Response, expected_code: int):
    """Проверка кода состояния"""
    current_code = response.status_code
    assert current_code == expected_code, \
    f'Ожидался статус код "{expected_code}", но получен {current_code}. Тело ответа {response.text}'


def assert_required_fields(response_data: dict, required_fields: list):
    """Проверка наличия требуемых полей в теле ответа"""
    for field in required_fields:
        assert field in response_data, f"Поле '{field}' отсутствует в ответе"


def assert_post_values(response_data: dict, post_data: dict):
    """Проверка значений поста в теле ответа"""
    assert response_data["title"]["raw"] == post_data["title"], "Значение поля title.raw не соответствует ожидаемому"
    assert response_data["content"]["raw"] == post_data["content"], "Значение поля content.raw не соответствует ожидаемому"
    assert response_data["status"] == post_data["status"], "Значение поля status не соответствует ожидаемому"


def assert_post_in_db(post_from_db: dict, post_data: dict):
    """Проверка данных поста в базе данных"""
    assert post_from_db["post_content"] == post_data["content"], "Содержимое поста не совпадает с ожидаемым"
    assert post_from_db["post_title"] == post_data["title"], "Заголовок поста не совпадает с ожидаемым"
    assert post_from_db["post_status"] == post_data["status"], "Статус поста не совпадает с ожидаемым"