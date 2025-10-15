from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class ClientCreate(BaseModel):
    name: str
    cpf: str
    email: EmailStr

class ClientRead(BaseModel):
    id: int
    name: str
    cpf: str
    email: EmailStr
    created_at: Optional[datetime]

    class Config:
        orm_mode = True

class FavoriteRead(BaseModel):
    id: int
    isbn: str
    title: Optional[str]
    authors: Optional[str]
    published_year: Optional[str]

    class Config:
        orm_mode = True
