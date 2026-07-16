import pytest

from helpers.assertions import (
    assert_status_code,
    assert_required_fields,
    assert_comment_values,
    assert_comment_in_db,
)


class TestComments:
    def test_add_comment(self, comments_api, db, created_post, create_comment_data):
        comment_data = create_comment_data(created_post)

        response = comments_api.create_comment(comment_data)
        response_data = response.json()
        comment_id = response_data["id"]
        assert_status_code(response, 201)

        assert_required_fields(response_data, ["id", "post", "content"])
        assert_comment_values(response_data, comment_data)

        comment_from_db = db.get_comment_by_id(comment_id)
        assert_comment_in_db(comment_from_db, comment_data)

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
        assert_comment_in_db(comment_from_db, comment_data)

    @pytest.mark.parametrize(
        "field, value", [("content", "My new comment"), ("author", "Anastasia Ivanova")]
    )
    def test_edit_comment(
        self, comments_api, db, post_with_comment, create_comment_data, field, value
    ):
        edited_comment = create_comment_data(
            post_with_comment["post_id"], **{field: value}
        )

        response = comments_api.edit_comment(
            post_with_comment["comment_id"], edited_comment
        )
        response_data = response.json()
        comment_id = response_data["id"]
        assert_status_code(response, 200)
        assert_required_fields(response_data, ["id", "post", "content"])
        assert_comment_values(response_data, edited_comment)
        comment_from_db = db.get_comment_by_id(comment_id)
        assert_comment_in_db(comment_from_db, edited_comment)

    def test_move_to_bucket_comment(self, comments_api, post_with_comment, db):
        response = comments_api.move_to_bucket_comment(post_with_comment["comment_id"])
        response_data = response.json()
        assert_status_code(response, 200)
        assert_required_fields(response_data, ["id"])
        comment_from_db = db.get_comment_by_id(post_with_comment["comment_id"])
        assert comment_from_db["comment_approved"] == "trash", (
            "Комментарий не перемещен в корзину"
        )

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

        assert comment_from_db is None, "Комментарий не перемещен в корзину"
