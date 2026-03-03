from pydantic import BaseModel, ConfigDict, EmailStr


class UserRequestAdd(BaseModel):
    nickname: str
    email: EmailStr
    password: str

class UserAdd(BaseModel):
    nickname: str
    email: EmailStr
    hashed_password: str


class User(BaseModel):
    id: int
    nickname: str
    email: EmailStr

    model_config = ConfigDict(from_attributes=True)

