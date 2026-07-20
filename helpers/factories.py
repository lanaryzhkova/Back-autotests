def build_post_payload(**kwargs) -> dict:
    """Создаёт payload для поста с дефолтными значениями."""
    payload = {"content": "content", "title": "title", "status": "publish"}
    payload.update(kwargs)
    return payload


def build_comment_payload(post_id: int, **kwargs) -> dict:
    """Создаёт payload для комментария с дефолтными значениями."""
    payload = {"post": post_id, "content": "My comment", "parent": 0}
    payload.update(kwargs)
    return payload
