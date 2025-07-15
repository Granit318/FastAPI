from fastapi import FastAPI

from app.models.models import Feedback, User


app = FastAPI()

fake_bd = []


@app.post("/feedback")
async def create_feedback(feedback: Feedback):
    fake_bd.append({"username": feedback.username, "message": feedback.message})
    return {f"Feedback received. Thank you, {feedback.username}!"}


@app.get("/feedback/{username}")
async def get_feedback(username: str):
    for user in fake_bd:
        if user["username"] == username:
            return user["message"]
