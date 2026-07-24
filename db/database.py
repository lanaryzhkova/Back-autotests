import allure
import pymysql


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
                """
                SELECT *
                FROM wp_posts
                WHERE ID = %s
                """,
                (post_id,),
            )
            return cursor.fetchone()

    @allure.step("Получить данные комментария (id {comment_id}) из БД")
    def get_comment_by_id(self, comment_id: int):
        """Получить комментарий по id"""
        with self.connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT *
                FROM wp_comments
                WHERE comment_ID = %s
                """,
                (comment_id,),
            )
            return cursor.fetchone()

    @allure.step("Добавить пост {post_data} в БД")
    def add_post(self, post_data: dict):
        """Добавить пост в БД"""
        slug = post_data["title"].lower().replace(" ", "-")

        with self.connection.cursor() as cursor:
            cursor.execute(
                """
                INSERT INTO wp_posts (
                    post_author,
                    post_date,
                    post_date_gmt,
                    post_content,
                    post_title,
                    post_excerpt,
                    post_status,
                    comment_status,
                    ping_status,
                    post_password,
                    post_name,
                    to_ping,
                    pinged,
                    post_modified,
                    post_modified_gmt,
                    post_content_filtered,
                    post_parent,
                    guid,
                    menu_order,
                    post_type,
                    post_mime_type,
                    comment_count
                )
                VALUES (
                    1,
                    NOW(),
                    UTC_TIMESTAMP(),
                    %s,
                    %s,
                    '',
                    %s,
                    'open',
                    'open',
                    '',
                    %s,
                    '',
                    '',
                    NOW(),
                    UTC_TIMESTAMP(),
                    '',
                    0,
                    '',
                    0,
                    'post',
                    '',
                    0
                )
                """,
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
            cursor.execute(
                """
                SELECT *
                FROM wp_posts
                WHERE post_status = 'publish'
                ORDER BY id DESC
                LIMIT 10
                """
            )
            return cursor.fetchall()

    @allure.step("Удалить пост по заголовку {title} из БД")
    def delete_post_by_title(self, title: str):
        """Удалить пост по заголовку"""
        with self.connection.cursor() as cursor:
            cursor.execute(
                """
                DELETE FROM wp_posts
                WHERE post_title LIKE %s
                """,
                (title,),
            )
            self.connection.commit()

    @allure.step("Добавить комментарий к посту {comment_data}")
    def add_comment_to_post(self, comment_data: dict):
        """Добавить комментарий к посту"""
        with self.connection.cursor() as cursor:
            cursor.execute(
                """
                INSERT INTO wp_comments (
                comment_post_ID,
                comment_author,
                comment_author_email,
                comment_author_url,
                comment_author_IP,
                comment_date,
                comment_date_gmt,
                comment_content,
                comment_karma,
                comment_approved,
                comment_agent,
                comment_type,
                comment_parent,
                user_id
            )
            VALUES (
                %s,
                'Author_1',
                'author1@test.com',
                '',
                '127.0.0.1',
                NOW(),
                UTC_TIMESTAMP(),
                %s,
                0,
                '1',
                '',
                'comment',
                %s,
                0
            );

                """,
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
                """
                DELETE FROM wp_comments
                WHERE comment_ID = %s
                """,
                (comment_id,),
            )
            self.connection.commit()

    @allure.step("Получить 10 последних комментариев из БД")
    def get_10_last_comments(self):
        """Получить 10 последних комментариев"""
        with self.connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT *
                FROM wp_comments
                WHERE comment_approved = 1
                ORDER BY comment_ID DESC
                LIMIT 10
                """
            )
            return cursor.fetchall()
