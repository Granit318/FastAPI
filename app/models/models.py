from pydantic import BaseModel


class User(BaseModel):
    username: str
    age: int


class Feedback(BaseModel):
    username: str
    message: str
