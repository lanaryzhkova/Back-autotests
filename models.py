from pydantic import BaseModel, Field

class Post(BaseModel):
    title: str | None = None
    content: str | None = None
    status: str | None = None


class Comment(BaseModel):
    post: int | None = None
    content: str | None = None
    parent: int | None = None
    author_name: str | None = None