from pydantic import BaseModel

class PostCreate(BaseModel):
    title: str
    content: str
    published: bool = True

class PostOut(PostCreate):
    id: int
    owner_id: int
    votes: int

    class Config:
        orm_mode = True
