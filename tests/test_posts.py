
import pytest

from helpers.assertions import assert_status_code, assert_required_fields, assert_post_in_db, assert_post_values

class TestPosts:
    """Класс для тестирования постов"""
    @pytest.mark.parametrize("status", 
                             ["publish", "draft"])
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
        assert_post_in_db(post_from_db, post_data)

        delete_response = posts_api.delete_post_permanently(post_id)
        assert_status_code(delete_response, 200)


    @pytest.mark.parametrize("field, value", 
                             [("title", "New title"),
                              ("content", "New content")])
    def test_edit_post(self, posts_api, created_post, create_post_data, db, field, value):
        """Тестирование редактирования поста"""
        edited_post = create_post_data(**{field: value})

        response = posts_api.edit_post(created_post, edited_post)

        assert_status_code(response, 200)

        response_data = response.json()
        post_id = response_data["id"]
        
        assert_required_fields(response_data, ["id", "title", "content", "status"])
        assert_post_values(response_data, edited_post)

        post_from_db = db.get_post_by_id(post_id)
        assert_post_in_db(post_from_db, edited_post)


    def test_move_to_bucket_post(self, posts_api, created_post, db):
        """Тестирование перемещения поста в корзину"""
        response = posts_api.move_to_bucket_post(created_post)
        response_data = response.json()

        assert_status_code(response, 200)
        assert_required_fields(response_data, ["id"])
        
        post_from_db = db.get_post_by_id(created_post)
        assert post_from_db["post_status"] == "trash", "Пост не перемещен в корзину"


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
        assert delete_response_data["deleted"], "Значение поля deleted не соответствует ожидаемому"

        post_from_db = db.get_post_by_id(post_id)
        assert post_from_db is None, 'Пост не был удалён из БД'