from pydantic import (
    BaseModel,
    EmailStr,
    Field,
)
from typing import Literal


class LoginRequest(BaseModel):

    email: EmailStr = Field(max_length=200)
    password: str = Field(min_length=15, max_length=128)

class TokenResponse(BaseModel):
    access_token = str 
    token_type: Literal["bearer"] = "bearer"