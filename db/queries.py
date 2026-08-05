INSERT_POST_QUERY = """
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
                """

SELECT_POST_BY_ID_QUERY = """
                SELECT *
                FROM wp_posts
                WHERE ID = %s
                """

SELECT_COMMENT_BY_ID_QUERY = """
SELECT *
FROM wp_comments
WHERE comment_ID = %s
"""

SELECT_10_LAST_POSTS_QUERY = """
                SELECT *
                FROM wp_posts
                WHERE post_status = 'publish'
                ORDER BY id DESC
                LIMIT 10
                """

DELETE_POST_BY_TITLE_QUERY = """
                DELETE FROM wp_posts
                WHERE post_title LIKE %s
                """

INSERT_COMMENT_QUERY = """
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

                """

DELETE_COMMENT_BY_ID_QUERY = """
                DELETE FROM wp_comments
                WHERE comment_ID = %s
                """

SELECT_10_LAST_COMMENTS_QUERY = """
                SELECT *
                FROM wp_comments
                WHERE comment_approved = 1
                ORDER BY comment_ID DESC
                LIMIT 10
                """
