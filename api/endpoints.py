POSTS_ENDPOINT = "/posts"
COMMENTS_ENDPOINT = "/comments"


def get_endpoint(
    resource: str, resource_id: int | None = None, force: bool = False
) -> str:
    """Собирает endpoint для работы с ресурсом."""
    endpoint = resource
    if resource_id is not None:
        endpoint = f"{endpoint}/{resource_id}"
    if force:
        endpoint = f"{endpoint}&force=true"
    return endpoint
