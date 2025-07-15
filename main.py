from fastapi import FastAPI

from app.models.models import User


app = FastAPI()


@app.post("/user")
async def create_user(user: User):
    return {"username": user.username, "age": user.age, "is_adult": user.age >= 18}
