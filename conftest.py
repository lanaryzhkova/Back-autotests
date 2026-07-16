import allure
import pytest
import os
from dotenv import load_dotenv

from api.posts_api import PostsApi
from api.comments_api import CommentsApi
from db.database import Database
from helpers.assertions import assert_status_code
from models import Post, Comment

load_dotenv()


@pytest.fixture(scope="session")
def get_base_url():
    """Возвращает BASE_URL из переменной окружения"""
    return os.getenv("BASE_URL")


@pytest.fixture()
def posts_api(get_base_url):
    """Возвращает клиент для работы с API постов"""
    return PostsApi(get_base_url)


@pytest.fixture()
def comments_api(get_base_url):
    """Возвращает клиент для работы с API комментариев"""
    return CommentsApi(get_base_url)


@pytest.fixture()
def create_post_data():
    """Возвращает функцию для генерации данных поста"""

    def _create_post_data(**kwargs):
        default_data = {"content": "content", "title": "title", "status": "publish"}

        default_data.update(kwargs)

        return Post(**default_data).model_dump(exclude_unset=True)

    return _create_post_data


@pytest.fixture()
def create_comment_data():
    """Возвращает функцию для генерации данных комментария"""

    def _create_comment_data(post_id, **kwargs):
        default_data = {"post": post_id, "content": "My comment", "parent": 0}

        default_data.update(kwargs)

        return Comment(**default_data).model_dump(exclude_unset=True)

    return _create_comment_data


@pytest.fixture()
def created_post(posts_api, create_post_data):
    """Создаёт тестовый пост и удаляет его после завершения теста"""
    with allure.step("Создать тестовый пост"):
        post_data = create_post_data()
        response = posts_api.create_post(post_data)
        assert_status_code(response, 201)
        post_id = response.json()["id"]

        yield post_id

        posts_api.delete_post_permanently(post_id)


@pytest.fixture()
def post_with_comment(comments_api, created_post, create_comment_data):
    """Создаёт тестовый пост и удаляет его после завершения теста"""
    with allure.step("Создать тестовый пост с комментарием"):
        comment_data = create_comment_data(created_post)

        response = comments_api.create_comment(comment_data)
        response_data = response.json()
        post_id = response_data["post"]
        comment_id = response_data["id"]
        assert_status_code(response, 201)

        yield {"post_id": post_id, "comment_id": comment_id}


@pytest.fixture
def db():
    """Предоставляет подключение к базе данных WordPress"""
    database = Database(
        host="localhost", user="wordpress", password="wordpress", database="wordpress"
    )

    yield database

    database.connection.close()
