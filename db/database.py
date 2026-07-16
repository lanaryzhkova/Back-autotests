import pymysql

class Database:
    """Класс для подключения БД и отправки запросов"""
    def __init__(self, host, user, password, database):
        self.connection = pymysql.connect(
            host=host,
            user=user,
            password=password,
            database=database,
            cursorclass=pymysql.cursors.DictCursor
        )

    def get_post_by_id(self, post_id):
        """Получить пост по id"""
        with self.connection.cursor() as cursor:
            cursor.execute(
                """
                SELECT ID, post_content, post_title, post_status
                FROM wp_posts
                WHERE ID = %s
                """,
                (post_id,)
            )
            return cursor.fetchone()