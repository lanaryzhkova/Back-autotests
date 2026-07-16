import allure
from requests import Response

from api.base_api import BaseAPI


class PostsApi(BaseAPI):
    """Класс для работы с постами"""

    POSTS_ENDPOINT = "/posts"

    @allure.step("Получить все посты")
    def get_posts(self) -> Response:
        """Запрос на получение всех постов"""
        return self.get_request(self.POSTS_ENDPOINT)

    @allure.step("Добавить пост")
    def create_post(self, data: dict) -> Response:
        """Запрос на добавление поста"""
        return self.post_request(self.POSTS_ENDPOINT, json=data)

    @allure.step("Отредактировать пост")
    def edit_post(self, post_id, data: dict) -> Response:
        """Запрос на редактирование поста"""
        endpoint = f"{self.POSTS_ENDPOINT}/{post_id}"
        return self.patch_request(endpoint, json=data)

    @allure.step("Переместить пост в корзину")
    def move_to_bucket_post(self, post_id: int) -> Response:
        """Запрос на перемещение поста в корзину"""
        endpoint = f"{self.POSTS_ENDPOINT}/{post_id}"
        return self.delete_request(endpoint)

    @allure.step("Удалить пост навсегда")
    def delete_post_permanently(self, post_id: int) -> Response:
        """Запрос на удаление поста навсегда"""
        endpoint = f"{self.POSTS_ENDPOINT}/{post_id}&force=true"
        return self.delete_request(endpoint)
