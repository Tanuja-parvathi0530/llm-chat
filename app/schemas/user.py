from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class UserCreate(BaseModel):  # request: what the API receives
    name: str = Field(min_length=1, max_length=50)
    mobile: str = Field(pattern=r"^\+?\d{10,14}$")
    email: EmailStr
    password: str = Field(min_length=8, max_length=64)


class UserResponse(BaseModel):  # response: what the API sends back (no password)
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    mobile: str
    email: EmailStr
    status: str
    create_date: datetime
