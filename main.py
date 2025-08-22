import uuid
from typing import Annotated

import itsdangerous
from fastapi import Cookie, Depends, FastAPI, Header, HTTPException, Request, Response, status
from fastapi.security import HTTPBasic, HTTPBasicCredentials

from app.core.appconfig import load_config as config
from app.models.models import CommonHeaders, User


app = FastAPI()
security = HTTPBasic()

users = [{"username": "user123", "password": "password123"}, {"username": "user456", "password": "password456"}]

fake_db: list[User] = [User(**user) for user in users]
sessions: dict = {}

token_serializer = itsdangerous.URLSafeTimedSerializer(secret_key=config().secret_key)

USER_DATA = [User(username="user1", password="123"), User(username="user2", password="456")]


def get_user_from_db(username: str) -> User | None:
    for user in USER_DATA:
        if user.username == username:
            return user
        return None


def authenticate_user(credentials: HTTPBasicCredentials = Depends(security)) -> User:
    user = get_user_from_db(credentials.username)
    if user is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Basic"},
        )
    return user


@app.get("/protected_resource/")
def get_protected_resource(user: User = Depends(authenticate_user)):
    return user


# @app.post("/login")
# async def login(user: User, response: Response):
#     for person in fake_db:
#         if user.username in person.username:
#             if user.password == person.password:
#                 user_id = str(uuid.uuid4())
#                 signature = token_serializer.dumps({'user_id': user_id})
#                 sessions[user.username] = user_id
#                 response.set_cookie(key="session_token", value=signature, httponly=True)
#                 return {"message": "куки установлены"}
#             else:
#                 return {"message": "Неверный пароль"}
#     return {"message": "Пользователь не найден"}
#
#
# @app.get("/user")
# async def user_info(session_token=Cookie()):
#     user_profile = token_serializer.loads(session_token)
#     if user_profile["user_id"] in sessions.values():
#         username = [username for username in sessions if sessions[username] == user_profile["user_id"]][0]
#         return {'username': username,
#                 'password': [user["password"] for user in users if user["username"] == username][0]}
#     else:
#         return {"message": "Unauthorized"}
#
#
# @app.get("/items/")
# async def read_items():
#     data = "Hello from here"
#     return Response(content=data, media_type="text/plain", headers={"Secret-Code": "12456"})
#
#
# def format_headers(user_agent, accept_language):
#     return {'User-Agent': user_agent,
#             'Accept-Language': accept_language}
#
#
# @app.get("/headers")
# async def get_headers(headers: Annotated[CommonHeaders, Header()]):
#     return format_headers(headers.user_agent, headers.accept_language)
#
# # raise HTTPException(status_code=400, detail="Required Headers Error")

# @app.post("/feedback", response_model=FeedbackResponse, status_code=status.HTTP_201_CREATED)
# async def create_feedback(feedback: Feedback, is_premium: bool = False):
#     fake_bd.append({"username": feedback.username, "message": feedback.message,
#                     "contact": {"email": feedback.contact.email, "phone": feedback.contact.phone}})
#     if is_premium:
#         return FeedbackResponse(
#             message=f"Спасибо, {feedback.username}! Ваш отзыв сохранен и будет рассмотрен в приоритетном порядке")
#     return FeedbackResponse(message=f"Ваш отзыв сохранен. Спасибо, {feedback.username}!")
#
#
# @app.get("/feedback/{username}")
# async def get_feedback(username: str):
#     for user in fake_bd:
#         if user["username"] == username:
#             return user["message"]
