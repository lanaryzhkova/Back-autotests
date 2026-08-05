import allure
from requests import Response


@allure.step("Проверить код состояния")
def assert_status_code(response: Response, expected_code: int):
    """Проверка кода состояния"""
    current_code = response.status_code
    assert current_code == expected_code, (
        f'Ожидался статус код "{expected_code}", но получен {current_code}. Тело ответа {response.text}'
    )


@allure.step("Проверить наличие полей в теле ответа")
def assert_required_fields(response_data: dict, required_fields: list):
    """Проверка наличия требуемых полей в теле ответа"""
    for field in required_fields:
        assert field in response_data, f"Поле '{field}' отсутствует в ответе"


@allure.step("Проверить значения полей в теле ответа для поста")
def assert_post_values(response_data: dict, post_data: dict):
    """Проверка значений поста в теле ответа"""
    assert response_data["title"]["raw"] == post_data["title"], (
        "Значение поля title.raw не соответствует ожидаемому"
    )
    assert response_data["content"]["raw"] == post_data["content"], (
        "Значение поля content.raw не соответствует ожидаемому"
    )
    assert response_data["status"] == post_data["status"], (
        "Значение поля status не соответствует ожидаемому"
    )


@allure.step("Проверить соответствие данных модели поста данным в БД")
def assert_post_model_matches_db(post_from_db: dict, post_data: dict):
    """Проверить соответствие данных модели поста данным в БД"""
    assert post_from_db["post_content"] == post_data["content"], (
        "Содержимое поста в БД не совпадает с ожидаемым"
    )
    assert post_from_db["post_title"] == post_data["title"], (
        "Заголовок поста в БД не совпадает с ожидаемым"
    )
    assert post_from_db["post_status"] == post_data["status"], (
        "Статус поста в БД не совпадает с ожидаемым"
    )


@allure.step("Проверить значения полей в теле ответа для комментария")
def assert_comment_values(response_data: dict, comment_data: dict):
    """Проверка значений комментария в теле ответа"""
    assert response_data["content"]["raw"] == comment_data["content"], (
        "Значение поля content.raw не соответствует ожидаемому"
    )
    assert response_data["post"] == comment_data["post"], (
        "Значение поля post не соответствует ожидаемому"
    )
    assert response_data["parent"] == comment_data["parent"], (
        "Значение поля parent не соответствует ожидаемому"
    )
    if "author_name" in comment_data:
        assert response_data["author_name"] == comment_data["author_name"], (
            "Значение поля author_name не соответствует ожидаемому"
        )


@allure.step("Проверить соответствие данных модели комментария данным в БД")
def assert_сomment_model_matches_db(comment_from_db: dict, comment_data: dict):
    """Проверить соответствие данных модели комментария данным в БД"""
    assert comment_from_db["comment_content"] == comment_data["content"], (
        "Текст комментария в БД не совпадает с ожидаемым"
    )
    assert comment_from_db["comment_post_ID"] == comment_data["post"], (
        "Пост комментария в БД не совпадает с ожидаемым"
    )
    assert comment_from_db["comment_parent"] == comment_data["parent"], (
        "Родительский элемент комментария в БД не совпадает с ожидаемым"
    )
    if "author_name" in comment_data:
        assert comment_from_db["comment_author"] == comment_data["author_name"], (
            "Автор комментария в БД не совпадает с ожидаемым"
        )


@allure.step("Сравнить данные поста из тела ответа и БД")
def assert_post_response_matches_db(data_from_db, response_data):
    """Проверка соответствия данных поста из тела ответа и БД"""
    if isinstance(data_from_db, dict):
        data_from_db = [data_from_db]
    if isinstance(response_data, dict):
        response_data = [response_data]

    assert len(data_from_db) == len(response_data), (
        "Количество постов в БД и ответе API не совпадает"
    )
    for post_from_db, post_from_response in zip(data_from_db, response_data):
        assert post_from_db["ID"] == post_from_response["id"], "ID поста не совпадает"
        assert post_from_db["post_title"] == post_from_response["title"]["rendered"], (
            "Заголовок поста в БД не совпадает"
        )
        assert (
            post_from_db["post_content"] in post_from_response["content"]["rendered"]
        ), "Содержимое поста в БД не совпадает"
        assert post_from_db["post_status"] == post_from_response["status"], (
            "Статус поста в БД не совпадает"
        )


@allure.step("Сравнить данные комментария из тела ответа и БД")
def assert_comment_response_matches_db(data_from_db, response_data):
    """Проверка соответствия данных комментария из тела ответа и БД"""
    if isinstance(data_from_db, dict):
        data_from_db = [data_from_db]
    if isinstance(response_data, dict):
        response_data = [response_data]

    assert len(data_from_db) == len(response_data), (
        "Количество комментариев в БД и ответе API не совпадает"
    )
    for comment_from_db, comment_from_response in zip(data_from_db, response_data):
        assert comment_from_db["comment_ID"] == comment_from_response["id"], (
            "ID комментария не совпадает"
        )
        assert comment_from_db["comment_post_ID"] == comment_from_response["post"], (
            "ID поста в БД не совпадает"
        )
        assert (
            comment_from_db["comment_content"]
            in comment_from_response["content"]["rendered"]
        ), "Содержимое комментария в БД не совпадает"
        assert comment_from_db["comment_parent"] == comment_from_response["parent"], (
            "Родительский элемент комментария в БД не совпадает"
        )
