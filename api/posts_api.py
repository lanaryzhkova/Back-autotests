import allure
from requests import HTTPError, Response

from api.base_api import BaseAPI
from api.endpoints import POSTS_ENDPOINT, get_endpoint


class PostsApi(BaseAPI):
    """Класс для работы с постами"""

    @allure.step("Получить 10 последних опубликованных постов (по умолчанию)")
    def get_posts(self) -> Response:
        """Запрос на получение 10 последних опубликованных постов"""
        return self.get_request(get_endpoint(POSTS_ENDPOINT))

    @allure.step("Добавить пост")
    def create_post(self, data: dict) -> Response:
        """Запрос на добавление поста"""
        return self.post_request(get_endpoint(POSTS_ENDPOINT), json=data)

    @allure.step("Отредактировать пост {post_id}")
    def edit_post(self, post_id, data: dict) -> Response:
        """Запрос на редактирование поста"""
        return self.patch_request(get_endpoint(POSTS_ENDPOINT, post_id), json=data)

    @allure.step("Переместить пост {post_id} в корзину")
    def move_to_bucket_post(self, post_id: int) -> Response:
        """Запрос на перемещение поста в корзину"""
        return self.delete_request(get_endpoint(POSTS_ENDPOINT, post_id))

    @allure.step("Удалить пост {post_id} навсегда")
    def delete_post_permanently(self, post_id: int) -> Response:
        """Запрос на удаление поста навсегда"""
        return self.delete_request(get_endpoint(POSTS_ENDPOINT, post_id, force=True))

    @allure.step("Получить пост по id {post_id}")
    def get_post_by_id(self, post_id: int) -> Response:
        """Запрос на получение поста по id"""
        try:
            return self.get_request(get_endpoint(POSTS_ENDPOINT, post_id))
        except HTTPError as e:
            if e.response.status_code == 404:
                return e.response
            raise
