import allure
import pymysql

from db.queries import (DELETE_COMMENT_BY_ID_QUERY, DELETE_POST_BY_TITLE_QUERY,
                        INSERT_COMMENT_QUERY, INSERT_POST_QUERY,
                        SELECT_10_LAST_COMMENTS_QUERY,
                        SELECT_10_LAST_POSTS_QUERY, SELECT_COMMENT_BY_ID_QUERY,
                        SELECT_POST_BY_ID_QUERY)


class Database:
    """Класс для подключения БД и отправки запросов"""

    def __init__(self, host, user, password, database):
        self.connection = pymysql.connect(
            host=host,
            user=user,
            password=password,
            database=database,
            cursorclass=pymysql.cursors.DictCursor,
        )

    @allure.step("Получить данные поста (id {post_id}) из БД")
    def get_post_by_id(self, post_id: int):
        """Получить пост по id"""
        with self.connection.cursor() as cursor:
            cursor.execute(
                SELECT_POST_BY_ID_QUERY,
                (post_id,),
            )
            return cursor.fetchone()

    @allure.step("Получить данные комментария (id {comment_id}) из БД")
    def get_comment_by_id(self, comment_id: int):
        """Получить комментарий по id"""
        with self.connection.cursor() as cursor:
            cursor.execute(
                SELECT_COMMENT_BY_ID_QUERY,
                (comment_id,),
            )
            return cursor.fetchone()

    @allure.step("Добавить пост {post_data} в БД")
    def add_post(self, post_data: dict):
        """Добавить пост в БД"""
        slug = post_data["title"].lower().replace(" ", "-")

        with self.connection.cursor() as cursor:
            cursor.execute(
                INSERT_POST_QUERY,
                (
                    post_data["content"],
                    post_data["title"],
                    post_data["status"],
                    slug,
                ),
            )
            self.connection.commit()
            return cursor.lastrowid

    @allure.step("Получить 10 последних постов из БД")
    def get_10_last_posts(self):
        """Получить 10 последних постов"""
        with self.connection.cursor() as cursor:
            cursor.execute(SELECT_10_LAST_POSTS_QUERY)
            return cursor.fetchall()

    @allure.step("Удалить пост по заголовку {title} из БД")
    def delete_post_by_title(self, title: str):
        """Удалить пост по заголовку"""
        with self.connection.cursor() as cursor:
            cursor.execute(
                DELETE_POST_BY_TITLE_QUERY,
                (title,),
            )
            self.connection.commit()

    @allure.step("Добавить комментарий к посту {comment_data}")
    def add_comment_to_post(self, comment_data: dict):
        """Добавить комментарий к посту"""
        with self.connection.cursor() as cursor:
            cursor.execute(
                INSERT_COMMENT_QUERY,
                (
                    comment_data["post"],
                    comment_data["content"],
                    comment_data["parent"],
                ),
            )
            self.connection.commit()
            return cursor.lastrowid

    @allure.step("Удалить комментарий id: {comment_id} из БД")
    def delete_comment_by_id(self, comment_id: str):
        """Удалить комментарий по id"""
        with self.connection.cursor() as cursor:
            cursor.execute(
                DELETE_COMMENT_BY_ID_QUERY,
                (comment_id,),
            )
            self.connection.commit()

    @allure.step("Получить 10 последних комментариев из БД")
    def get_10_last_comments(self):
        """Получить 10 последних комментариев"""
        with self.connection.cursor() as cursor:
            cursor.execute(SELECT_10_LAST_COMMENTS_QUERY)
            return cursor.fetchall()
