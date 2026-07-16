import allure
from requests import Response

from api.base_api import BaseAPI


class CommentsApi(BaseAPI):
    """Класс для работы с комментариями"""

    COMMENTS_ENDPOINT = "/comments"

    @allure.step("Добавить комментарий")
    def create_comment(self, data: dict) -> Response:
        """Запрос на добавление комментария к посту"""
        return self.post_request(self.COMMENTS_ENDPOINT, json=data)

    @allure.step("Изменить комментарий")
    def edit_comment(self, comment_id: int, data: dict) -> Response:
        """Запрос на редактирование комментария к посту"""
        endpoint = f"{self.COMMENTS_ENDPOINT}/{comment_id}"
        return self.patch_request(endpoint, json=data)

    @allure.step("Переместить комментарий в корзину")
    def move_to_bucket_comment(self, comment_id: int) -> Response:
        endpoint = f"{self.COMMENTS_ENDPOINT}/{comment_id}"
        return self.delete_request(endpoint)

    @allure.step("Удалить комментарий навсегда")
    def delete_comment_permanently(self, comment_id: int) -> Response:
        endpoint = f"{self.COMMENTS_ENDPOINT}/{comment_id}&force=True"
        return self.delete_request(endpoint)
