from datetime import datetime

from pydantic import (
    BaseModel,
    ConfigDict,
    EmailStr,
    Field,
    field_validator,
)


class UserCreate(BaseModel):
    gmail: EmailStr = Field(max_length=200)
    name: str = Field(min_length=1, max_length=200)
    password: str = Field(min_length=15, max_length=128)

    @field_validator("name", "gmail", mode="before")
    @classmethod
    def strip_surrounding_whitespace(cls, value):
        if isinstance(value, str):
            return value.strip()
        return value


class UserRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    gmail: EmailStr
    name: str
    is_active: bool
    created_at: datetime