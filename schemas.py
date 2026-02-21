from pydantic import BaseModel
from typing import Optional
from uuid import UUID
from datetime import datetime

# USER
class UserBase(BaseModel):
    username: str
    email: str

class UserCreate(UserBase):
    pass

class UserResponse(UserBase):
    id: UUID
    created_at: datetime

    class Config:
        from_attributes = True


# BOOK
class BookBase(BaseModel):
    title: str
    author: Optional[str] = None
    published_year: Optional[int] = None

class BookCreate(BookBase):
    pass

class BookResponse(BookBase):
    id: UUID
    created_at: datetime

    class Config:
        from_attributes = True


# QUOTE
class QuoteBase(BaseModel):
    content: str
    user_id: UUID
    book_id: Optional[UUID] = None

class QuoteCreate(QuoteBase):
    pass

class QuoteResponse(QuoteBase):
    id: UUID
    created_at: datetime
    book_title: Optional[str] = None

    class Config:
        from_attributes = True