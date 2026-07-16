from api.base_api import BaseAPI


class PostsApi(BaseAPI):
    """Класс для работы с постами"""
    POSTS_ENDPOINT = '/posts'

    def get_posts(self):
        """Запрос на получение всех постов"""
        response = self.get_request(self.POSTS_ENDPOINT)
        return response


    def create_post(self, data):
        """Запрос на добавление поста"""
        response = self.post_request(self.POSTS_ENDPOINT, json = data)
        return response


    def edit_post(self, post_id, data):
        """Запрос на редактирование поста"""
        endpoint = f'{self.POSTS_ENDPOINT}/{post_id}'
        response = self.patch_request(endpoint, json = data)
        return response


    def move_to_bucket_post(self, post_id):
        """Запрос на перемещение поста в корзину"""
        endpoint = f'{self.POSTS_ENDPOINT}/{post_id}'
        response = self.delete_request(endpoint)
        return response


    def delete_post_permanently(self, post_id):
        """Запрос на удаление поста навсегда"""
        endpoint = f'{self.POSTS_ENDPOINT}/{post_id}&force=true'
        response = self.delete_request(endpoint)
        return response