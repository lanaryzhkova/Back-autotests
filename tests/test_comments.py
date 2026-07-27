import allure
import pytest

from helpers.assertions import (assert_comment_response_matches_db,
                                assert_comment_values, assert_required_fields,
                                assert_status_code,
                                assert_сomment_model_matches_db)


@allure.epic("WordPress API")
@allure.feature("Комментарии к постам")
class TestComments:
    """Класс для тестирования комментариев"""

    @allure.story("Добавить комментарий")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_add_comment(self, comments_api, db, created_post, create_comment_data):
        comment_data = create_comment_data(created_post)

        response = comments_api.create_comment(comment_data)
        response_data = response.json()
        comment_id = response_data["id"]
        assert_status_code(response, 201)

        assert_required_fields(response_data, ["id", "post", "content"])
        assert_comment_values(response_data, comment_data)

        comment_from_db = db.get_comment_by_id(comment_id)
        assert_сomment_model_matches_db(comment_from_db, comment_data)

    @allure.story("Добавить ответ на комментарий")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_add_reply_to_comment(
        self, comments_api, db, post_with_comment, create_comment_data
    ):
        comment_data = create_comment_data(
            post_with_comment["post_id"],
            parent=post_with_comment["comment_id"],
            content="Reply",
        )

        response = comments_api.create_comment(comment_data)
        response_data = response.json()
        comment_id = response_data["id"]
        assert_status_code(response, 201)
        assert_required_fields(response_data, ["id", "post", "content"])
        assert_comment_values(response_data, comment_data)
        comment_from_db = db.get_comment_by_id(comment_id)
        assert_сomment_model_matches_db(comment_from_db, comment_data)

    @allure.story("Изменить комментарий")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.parametrize(
        "field, value",
        [("content", "My new comment"), ("author_name", "Anastasia Ivanova")],
        ids=["Edit text", "Edit Author"],
    )
    def test_edit_comment(
        self, comments_api, db, post_with_comment, create_comment_data, field, value
    ):
        edited_comment = create_comment_data(
            post_with_comment["post_id"], **{field: value}
        )
        print(edited_comment)
        response = comments_api.edit_comment(
            post_with_comment["comment_id"], edited_comment
        )
        response_data = response.json()
        comment_id = response_data["id"]
        assert_status_code(response, 200)
        assert_required_fields(response_data, ["id", "post", "content"])
        assert_comment_values(response_data, edited_comment)
        comment_from_db = db.get_comment_by_id(comment_id)
        assert_сomment_model_matches_db(comment_from_db, edited_comment)

    @allure.story("Переместить комментарий в корзину")
    @allure.severity(allure.severity_level.NORMAL)
    def test_move_to_bucket_comment(self, comments_api, post_with_comment, db):
        response = comments_api.move_to_bucket_comment(post_with_comment["comment_id"])
        response_data = response.json()
        assert_status_code(response, 200)
        assert_required_fields(response_data, ["id"])
        comment_from_db = db.get_comment_by_id(post_with_comment["comment_id"])
        with allure.step("Проверить статус записи в БД"):
            assert comment_from_db["comment_approved"] == "trash", (
                "Комментарий не перемещен в корзину"
            )

    @allure.story("Удалить коммментарий навсегда")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_delete_comment_permanently(self, comments_api, post_with_comment, db):
        response = comments_api.delete_comment_permanently(
            post_with_comment["comment_id"]
        )
        response_data = response.json()
        assert_status_code(response, 200)
        assert_required_fields(response_data, ["deleted"])
        assert response_data["deleted"], (
            "Значение поля deleted не соответствует ожидаемому"
        )
        comment_from_db = db.get_comment_by_id(post_with_comment["comment_id"])
        with allure.step("Проверить отсутствие записи в БД"):
            assert comment_from_db is None, "Комментарий не перемещен в корзину"

    @allure.story("Получить список последних 10 комментариев (поведение по умолчанию)")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_10_last_comments(
        self, comments_api, create_post_data, create_comment_data, db
    ):
        """Тестирование получения 10 последних комментариев"""
        post_data = create_post_data()
        post_id = db.add_post(post_data)
        comment_data = create_comment_data(post_id)

        for i in range(1, 10):
            db.add_comment_to_post(
                {
                    "post": comment_data["post"],
                    "content": f"D2 {comment_data['content']}",
                    "parent": comment_data["parent"],
                }
            )

        response = comments_api.get_10_last_comments()
        response_data = response.json()

        assert_status_code(response, 200)

        for comment in response_data:
            assert_required_fields(comment, ["id", "post", "content"])

        comments_from_db = db.get_10_last_comments()
        assert_comment_response_matches_db(comments_from_db, response_data)

        for comment in response_data:
            db.delete_comment_by_id(comment["id"])

        db.delete_post_by_title(f"{post_data['title']}%")

    @allure.story("Получить комментарий по существующему id")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_comment_by_exist_id(
        self, comments_api, create_post_data, create_comment_data, db
    ):
        """Тестирование получения комментария по id"""
        post_data = create_post_data()
        post_id = db.add_post(post_data)

        comment_data = create_comment_data(post_id, content="D2 Comment")
        comment_id = db.add_comment_to_post(comment_data)

        response = comments_api.get_comment_by_id(comment_id)
        response_data = response.json()

        assert_status_code(response, 200)
        assert_required_fields(response_data, ["id", "post", "content"])

        comment_from_db = db.get_comment_by_id(comment_id)
        assert_comment_response_matches_db(comment_from_db, response_data)

        db.delete_comment_by_id(comment_id)
        db.delete_post_by_title(f"{post_data['title']}%")

    @allure.story("Получить комментарий по несуществующему id")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_comment_by_not_exist_id(self, comments_api):
        """Тестирование получения комментария по несуществующему id"""
        response = comments_api.get_comment_by_id(0)
        response_data = response.json()

        assert_status_code(response, 404)
        assert_required_fields(response_data, ["code", "message"])
        assert response_data["code"] == "rest_comment_invalid_id"
        assert response_data["message"] == "Неверный ID комментария."
