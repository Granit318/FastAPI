import re

import phonenumbers
from pydantic import BaseModel, EmailStr, Field, field_validator


class User(BaseModel):
    username: str
    password: str


class Contact(BaseModel):
    email: EmailStr
    phone: str | None = Field(None, description="Users phone", examples=["+375291111111"], min_length=7, max_length=15)

    @field_validator("phone", mode="before")
    def validate_phone(cls, number):
        try:
            parsed_number = phonenumbers.parse(number, keep_raw_input=True)
            phonenumbers.is_valid_number(parsed_number)
        except:
            raise ValueError("Invalid phone number")
        return parsed_number


class Feedback(BaseModel):
    username: str = Field(min_length=2, max_length=50)
    message: str = Field(min_length=10, max_length=500)
    contact: Contact

    @field_validator("message", mode="before")
    def validate_message(cls, message):
        bad_words = ["редиска", "бяка", "козявка"]
        pattern = r"\b(?:" + "|".join(w[:-1] for w in bad_words) + "(а|и|е|у|ой|ою)" + r")\w*\b"
        if re.search(pattern, message, re.IGNORECASE):
            raise ValueError(f"Использование недопустимых слов.")

        return message


class FeedbackResponse(BaseModel):
    message: str = Field(min_length=10, max_length=500)


class CommonHeaders(BaseModel):
    user_agent: str
    accept_language: str | None = Field(examples=["ru,ru-RU;q=0.9,en-US;q=0.8,en;q=0.7,be;q=0.6"])
