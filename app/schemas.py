from pydantic import BaseModel

class UserCreate(BaseModel):
    username: str
    password: str
    role: str

class BookCreate(BaseModel):
    title: str
    author: str
    price: float
    quantity: int

class SaleCreate(BaseModel):
    book_id: int
    quantity: int