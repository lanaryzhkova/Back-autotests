import allure
import pytest

from helpers.assertions import (assert_post_model_matches_db,
                                assert_post_response_matches_db,
                                assert_post_values, assert_required_fields,
                                assert_status_code)


@allure.epic("WordPress API")
@allure.feature("Посты")
class TestPosts:
    """Класс для тестирования постов"""

    @allure.story("Добавить пост на страницу")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.parametrize(
        "status",
        ["publish", "draft"],
        ids=["Publish Post", "Draft Post"],
    )
    def test_publish_post(self, posts_api, create_post_data, db, status):
        """Тестирование добавления поста"""
        post_data = create_post_data(status=status)

        create_response = posts_api.create_post(post_data)
        assert_status_code(create_response, 201)

        response_data = create_response.json()
        post_id = response_data["id"]

        assert_required_fields(response_data, ["id", "title", "content", "status"])
        assert_post_values(response_data, post_data)

        post_from_db = db.get_post_by_id(post_id)
        assert_post_model_matches_db(post_from_db, post_data)

        delete_response = posts_api.delete_post_permanently(post_id)
        assert_status_code(delete_response, 200)

    @allure.story("Редактировать пост на странице")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.parametrize(
        "field, value", [("title", "New title"), ("content", "New content")]
    )
    def test_edit_post(
        self, posts_api, created_post, create_post_data, db, field, value
    ):
        """Тестирование редактирования поста"""
        edited_post = create_post_data(**{field: value})

        response = posts_api.edit_post(created_post, edited_post)

        assert_status_code(response, 200)

        response_data = response.json()
        post_id = response_data["id"]

        assert_required_fields(response_data, ["id", "title", "content", "status"])
        assert_post_values(response_data, edited_post)

        post_from_db = db.get_post_by_id(post_id)
        assert_post_model_matches_db(post_from_db, edited_post)

    @allure.story("Переместить пост в корзину")
    @allure.severity(allure.severity_level.NORMAL)
    def test_move_to_bucket_post(self, posts_api, created_post, db):
        """Тестирование перемещения поста в корзину"""
        response = posts_api.move_to_bucket_post(created_post)
        response_data = response.json()

        assert_status_code(response, 200)
        assert_required_fields(response_data, ["id"])

        post_from_db = db.get_post_by_id(created_post)
        with allure.step("Проверить статус записи в БД"):
            assert post_from_db["post_status"] == "trash", "Пост не перемещен в корзину"

    @allure.story("Удалить пост навсегда")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_delete_post_permanently(self, posts_api, create_post_data, db):
        """Тестирование удаления поста навсегда"""
        post_data = create_post_data()
        сreate_response = posts_api.create_post(post_data)

        assert_status_code(сreate_response, 201)
        post_id = сreate_response.json()["id"]

        delete_response = posts_api.delete_post_permanently(post_id)
        delete_response_data = delete_response.json()

        assert_status_code(delete_response, 200)
        assert_required_fields(delete_response_data, ["deleted"])
        assert delete_response_data["deleted"], (
            "Значение поля deleted не соответствует ожидаемому"
        )

        post_from_db = db.get_post_by_id(post_id)
        with allure.step("Проверить отсутствие записи в БД"):
            assert post_from_db is None, "Пост не был удалён из БД"

    @allure.story(
        "Получить список последних 10 опубликованных постов (поведение по умолчанию)"
    )
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_10_last_posts(self, posts_api, db, create_post_data):
        """Тестирование получения 10 последних опубликованных постов"""
        post_data = create_post_data()
        for i in range(1, 11):
            db.add_post(
                {
                    "title": f"D2 {post_data['title']}{i}",
                    "content": f"D2 {post_data['content']}{i}",
                    "status": f"{post_data['status']}",
                }
            )
        response = posts_api.get_posts()
        assert_status_code(response, 200)

        response_data = response.json()
        assert len(response_data) == 10, "Количество полученных постов не равно 10"

        for post in response_data:
            assert_required_fields(post, ["id", "title", "content", "status"])

        last_10_posts_from_db = db.get_10_last_posts()
        assert_post_response_matches_db(last_10_posts_from_db, response_data)

        db.delete_post_by_title(f"D2 {post_data['title']}%")

    @allure.story("Получить пост по существующему id")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_post_exist_id(self, posts_api, db, create_post_data):
        """Тестирование получения поста по существующему id"""
        post_data = create_post_data()
        post_id = db.add_post(post_data)

        response = posts_api.get_post_by_id(post_id)
        assert_status_code(response, 200)

        response_data = response.json()
        assert_required_fields(response_data, ["id", "title", "content", "status"])

        post_from_db = db.get_post_by_id(post_id)
        assert_post_response_matches_db(post_from_db, response_data)

        db.delete_post_by_title(f"{post_data['title']}%")

    @allure.story("Получить пост по несуществующему id")
    @allure.severity(allure.severity_level.NORMAL)
    def test_post_not_exist_id(self, posts_api):
        """Тестирование получения поста по несуществующему id"""
        response = posts_api.get_post_by_id(0)
        assert_status_code(response, 404)

        response_data = response.json()
        assert_required_fields(response_data, ["code", "message"])
        assert response_data["code"] == "rest_post_invalid_id"
        assert response_data["message"] == "Неверный ID записи."
