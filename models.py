from pydantic import BaseModel


class Post(BaseModel):
    title: str = "title"
    content: str = "content"
    status: str = "publish"


class Comment(BaseModel):
    post: int
    content: str = "My comment"
    parent: int = 0
    author_name: str | None = None
