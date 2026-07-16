from api.base_api import BaseAPI


class CommentsApi(BaseAPI):
    """Класс для работы с комментариями"""

    COMMENTS_ENDPOINT = "/comments"

    def create_comment(self, data):
        """Запрос на добавление комментария к посту"""
        return self.post_request(self.COMMENTS_ENDPOINT, json=data)

    def edit_comment(self, comment_id, data):
        """Запрос на редактирование комментария к посту"""
        endpoint = f"{self.COMMENTS_ENDPOINT}/{comment_id}"
        return self.patch_request(endpoint, json=data)

    def move_to_bucket_comment(self, comment_id):
        endpoint = f"{self.COMMENTS_ENDPOINT}/{comment_id}"
        return self.delete_request(endpoint)

    def delete_comment_permanently(self, comment_id):
        endpoint = f"{self.COMMENTS_ENDPOINT}/{comment_id}&force=True"
        return self.delete_request(endpoint)
