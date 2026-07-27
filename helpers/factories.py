from models import Comment, Post


def build_post_payload(**kwargs):
    """Создаёт payload для поста с дефолтными значениями."""
    return Post(**kwargs).model_dump(exclude_none=True)


def build_comment_payload(post_id: int, **kwargs):
    """Создаёт payload для комментария с дефолтными значениями."""
    return Comment(post=post_id, **kwargs).model_dump(exclude_none=True)
