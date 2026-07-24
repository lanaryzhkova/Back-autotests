import allure
from requests import HTTPError, Response

from api.base_api import BaseAPI
from api.endpoints import COMMENTS_ENDPOINT, get_endpoint


class CommentsApi(BaseAPI):
    """Класс для работы с комментариями"""

    @allure.step("Добавить комментарий")
    def create_comment(self, data: dict) -> Response:
        """Запрос на добавление комментария к посту"""
        return self.post_request(get_endpoint(COMMENTS_ENDPOINT), json=data)

    @allure.step("Изменить комментарий {comment_id}")
    def edit_comment(self, comment_id: int, data: dict) -> Response:
        """Запрос на редактирование комментария к посту"""
        return self.patch_request(
            get_endpoint(COMMENTS_ENDPOINT, comment_id), json=data
        )

    @allure.step("Переместить комментарий {comment_id} в корзину")
    def move_to_bucket_comment(self, comment_id: int) -> Response:
        return self.delete_request(get_endpoint(COMMENTS_ENDPOINT, comment_id))

    @allure.step("Удалить комментарий {comment_id} навсегда")
    def delete_comment_permanently(self, comment_id: int) -> Response:
        return self.delete_request(
            get_endpoint(COMMENTS_ENDPOINT, comment_id, force=True)
        )

    @allure.step("Получить комментарий по id {comment_id}")
    def get_comment_by_id(self, comment_id: int) -> Response:
        try:
            return self.get_request(get_endpoint(COMMENTS_ENDPOINT, comment_id))
        except HTTPError as e:
            if e.response.status_code == 404:
                return e.response
            raise

    @allure.step("Получить 10 последних комментариев (по умолчанию)")
    def get_10_last_comments(self) -> Response:
        return self.get_request(get_endpoint(COMMENTS_ENDPOINT))
