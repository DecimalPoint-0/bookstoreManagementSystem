from sqlalchemy import Column, Integer, String, Float, DateTime
from app.core.database import Base

class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    author = Column(String)
    price = Column(Float)
    quantity = Column(Integer)
    updatedAt = Column(DateTime)